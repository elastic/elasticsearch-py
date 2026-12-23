#  Licensed to Elasticsearch B.V. under one or more contributor
#  license agreements. See the NOTICE file distributed with
#  this work for additional information regarding copyright
#  ownership. Elasticsearch B.V. licenses this file to you under
#  the Apache License, Version 2.0 (the "License"); you may
#  not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
# 	http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing,
#  software distributed under the License is distributed on an
#  "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
#  KIND, either express or implied.  See the License for the
#  specific language governing permissions and limitations
#  under the License.

import base64
import ipaddress
from datetime import date, datetime, time, timedelta, tzinfo
from typing import Optional, cast

import pytest
from dateutil import tz

from elasticsearch import dsl
from elasticsearch.dsl import (
    AttrDict,
    AttrList,
    InnerDoc,
    Range,
    ValidationException,
    field,
)


def test_date_range_deserialization() -> None:
    data = {"lt": "2018-01-01T00:30:10"}

    r = field.DateRange().deserialize(data)

    assert isinstance(r, Range)
    assert r.lt == datetime(2018, 1, 1, 0, 30, 10)


def test_boolean_deserialization() -> None:
    bf = field.Boolean()

    assert not bf.deserialize("false")
    assert not bf.deserialize(False)
    assert not bf.deserialize("")
    assert not bf.deserialize(0)

    assert bf.deserialize(True)
    assert bf.deserialize("true")
    assert bf.deserialize(1)


def test_datetime_deserialization() -> None:
    f = field.Date()
    dt = datetime.now()
    assert dt == f._deserialize(dt.isoformat())

    d = date.today()
    assert datetime.combine(d, time()) == f._deserialize(d.isoformat())


def test_date_deserialization() -> None:
    f = field.Date(format="yyyy-MM-dd")
    d = date.today()
    assert d == f._deserialize(d.isoformat())

    dt = datetime.now()
    assert dt.date() == f._deserialize(dt.isoformat())


def test_date_field_can_have_default_tz() -> None:
    f = field.Date(default_timezone="UTC")
    now = datetime.now()

    now_with_tz = cast(datetime, f._deserialize(now))

    assert now_with_tz.tzinfo == tz.gettz("UTC")
    assert now.isoformat() + "+00:00" == now_with_tz.isoformat()

    now_with_tz = cast(datetime, f._deserialize(now.isoformat()))

    assert now_with_tz.tzinfo == tz.gettz("UTC")
    assert now.isoformat() + "+00:00" == now_with_tz.isoformat()


def test_date_field_default_tz_for_epoch_milliseconds() -> None:
    f = field.Date(default_timezone="UTC")

    epoch = cast(datetime, f._deserialize(1704067200123))
    iso = cast(datetime, f._deserialize("2024-01-01T00:00:00.123"))

    assert epoch.utcoffset() == timedelta(0)
    assert epoch == iso
    assert epoch.microsecond == 123000
    assert sorted([iso, epoch]) == [iso, epoch]

    zero = cast(datetime, f._deserialize(0))
    assert zero == datetime(1970, 1, 1, tzinfo=tz.UTC)

    negative = cast(datetime, f._deserialize(-877))
    assert negative.timestamp() == pytest.approx(-0.877)
    assert negative.utcoffset() == timedelta(0)


def test_date_field_non_utc_default_tz_returns_epoch_milliseconds_in_utc() -> None:
    f = field.Date(default_timezone="Europe/Berlin")

    epoch = cast(datetime, f._deserialize(1704067200123))
    iso = cast(datetime, f._deserialize("2024-01-01T01:00:00.123"))

    assert epoch == datetime(2024, 1, 1, 0, 0, 0, 123000, tzinfo=tz.UTC)
    assert epoch.utcoffset() == timedelta(0)
    assert epoch == iso
    assert sorted([iso, epoch]) == [iso, epoch]


def test_date_field_default_tz_keeps_epoch_milliseconds_ordered_across_dst() -> None:
    f = field.Date(default_timezone="America/New_York")

    # 05:59 and 06:00 UTC on 2023-11-05 fall either side of the New York
    # fall-back transition, so both have the local wall time 01:xx.
    before = cast(datetime, f._deserialize(1699163940000))
    after = cast(datetime, f._deserialize(1699164000000))

    assert before < after
    assert after - before == timedelta(minutes=1)
    assert sorted([after, before]) == [before, after]


@pytest.mark.parametrize(
    "default_timezone, millis, expected",
    [
        (
            "Europe/Berlin",
            253402300799000,
            datetime(9999, 12, 31, 23, 59, 59, tzinfo=tz.UTC),
        ),
        (
            "America/New_York",
            -62135596800000,
            datetime(1, 1, 1, tzinfo=tz.UTC),
        ),
    ],
)
def test_date_field_default_tz_handles_epoch_milliseconds_at_date_limits(
    default_timezone: str, millis: int, expected: datetime
) -> None:
    f = field.Date(default_timezone=default_timezone)

    assert f._deserialize(millis) == expected


def test_date_field_custom_tzinfo_default_tz_for_epoch_milliseconds() -> None:
    class PlusTwo(tzinfo):
        def utcoffset(self, dt: Optional[datetime]) -> timedelta:
            return timedelta(hours=2)

        def dst(self, dt: Optional[datetime]) -> None:
            return None

    f = field.Date(default_timezone=PlusTwo())

    epoch = cast(datetime, f._deserialize(1704067200123))
    iso = cast(datetime, f._deserialize("2024-01-01T02:00:00.123"))

    assert epoch == iso


def test_date_field_without_default_tz_keeps_naive_epoch_milliseconds() -> None:
    f = field.Date()

    assert f._deserialize(1704067200123) == datetime(2024, 1, 1, 0, 0, 0, 123000)


def test_custom_field_car_wrap_other_field() -> None:
    class MyField(field.CustomField):
        @property
        def builtin_type(self) -> field.Text:
            return field.Text(**self._params)

    assert {"type": "text", "index": "not_analyzed"} == MyField(
        index="not_analyzed"
    ).to_dict()


def test_field_from_dict() -> None:
    f = field.construct_field({"type": "text", "index": "not_analyzed"})

    assert isinstance(f, field.Text)
    assert {"type": "text", "index": "not_analyzed"} == f.to_dict()


def test_multi_fields_are_accepted_and_parsed() -> None:
    f = field.construct_field(
        "text",
        fields={"raw": {"type": "keyword"}, "eng": field.Text(analyzer="english")},
    )

    assert isinstance(f, field.Text)
    assert {
        "type": "text",
        "fields": {
            "raw": {"type": "keyword"},
            "eng": {"type": "text", "analyzer": "english"},
        },
    } == f.to_dict()


def test_nested_provides_direct_access_to_its_fields() -> None:
    f = field.Nested(properties={"name": {"type": "text", "index": "not_analyzed"}})

    assert "name" in f
    assert f["name"] == field.Text(index="not_analyzed")


def test_field_supports_multiple_analyzers() -> None:
    f = field.Text(analyzer="snowball", search_analyzer="keyword")
    assert {
        "analyzer": "snowball",
        "search_analyzer": "keyword",
        "type": "text",
    } == f.to_dict()


def test_multifield_supports_multiple_analyzers() -> None:
    f = field.Text(
        fields={
            "f1": field.Text(search_analyzer="keyword", analyzer="snowball"),
            "f2": field.Text(analyzer="keyword"),
        }
    )
    assert {
        "fields": {
            "f1": {
                "analyzer": "snowball",
                "search_analyzer": "keyword",
                "type": "text",
            },
            "f2": {"analyzer": "keyword", "type": "text"},
        },
        "type": "text",
    } == f.to_dict()


def test_scaled_float() -> None:
    with pytest.raises(TypeError):
        field.ScaledFloat()  # type: ignore
    f = field.ScaledFloat(123)
    assert f.to_dict() == {"scaling_factor": 123, "type": "scaled_float"}


def test_ipaddress() -> None:
    f = field.Ip()
    assert f.deserialize("127.0.0.1") == ipaddress.ip_address("127.0.0.1")
    assert f.deserialize("::1") == ipaddress.ip_address("::1")
    assert f.serialize(f.deserialize("::1")) == "::1"
    assert f.deserialize(None) is None
    with pytest.raises(ValueError):
        assert f.deserialize("not_an_ipaddress")


def test_float() -> None:
    f = field.Float()
    assert f.deserialize("42") == 42.0
    assert f.deserialize(None) is None
    with pytest.raises(ValueError):
        assert f.deserialize("not_a_float")


def test_integer() -> None:
    f = field.Integer()
    assert f.deserialize("42") == 42
    assert f.deserialize(None) is None
    with pytest.raises(ValueError):
        assert f.deserialize("not_an_integer")


def test_binary() -> None:
    f = field.Binary()
    assert f.deserialize(base64.b64encode(b"42")) == b"42"
    assert f.deserialize(f.serialize(b"42")) == b"42"
    assert f.deserialize(None) is None


def test_constant_keyword() -> None:
    f = field.ConstantKeyword()
    assert f.to_dict() == {"type": "constant_keyword"}


def test_rank_features() -> None:
    f = field.RankFeatures()
    assert f.to_dict() == {"type": "rank_features"}


def test_object_dynamic_values() -> None:
    f = field.Object(dynamic=True)
    assert f.to_dict()["dynamic"] is True
    f = field.Object(dynamic=False)
    assert f.to_dict()["dynamic"] is False
    f = field.Object(dynamic="strict")
    assert f.to_dict()["dynamic"] == "strict"


def test_object_disabled() -> None:
    f = field.Object(enabled=False)
    assert f.to_dict() == {"type": "object", "enabled": False}


def test_object_constructor() -> None:
    expected = {"type": "object", "properties": {"inner_int": {"type": "integer"}}}

    class Inner(InnerDoc):
        inner_int = field.Integer()

    obj_from_doc = field.Object(doc_class=Inner)
    assert obj_from_doc.to_dict() == expected

    obj_from_props = field.Object(properties={"inner_int": field.Integer()})
    assert obj_from_props.to_dict() == expected

    with pytest.raises(ValidationException):
        field.Object(doc_class=Inner, properties={"inner_int": field.Integer()})

    with pytest.raises(ValidationException):
        field.Object(doc_class=Inner, dynamic=False)


def test_dynamic_object() -> None:
    f = field.Object(dynamic=True)
    assert f.deserialize({"a": "b"}).to_dict() == {"a": "b"}
    assert f.deserialize(AttrDict({"a": "b"})).to_dict() == {"a": "b"}
    assert f.serialize({"a": "b"}) == {"a": "b"}
    assert f.serialize(AttrDict({"a": "b"})) == {"a": "b"}


def test_dynamic_nested() -> None:
    f = field.Nested(dynamic=True)
    assert f.deserialize([{"a": "b"}, {"c": "d"}]) == [{"a": "b"}, {"c": "d"}]
    assert f.deserialize([AttrDict({"a": "b"}), {"c": "d"}]) == [
        {"a": "b"},
        {"c": "d"},
    ]
    assert f.deserialize(AttrList([AttrDict({"a": "b"}), {"c": "d"}])) == [
        {"a": "b"},
        {"c": "d"},
    ]
    assert f.serialize([{"a": "b"}, {"c": "d"}]) == [{"a": "b"}, {"c": "d"}]
    assert f.serialize([AttrDict({"a": "b"}), {"c": "d"}]) == [{"a": "b"}, {"c": "d"}]
    assert f.serialize(AttrList([AttrDict({"a": "b"}), {"c": "d"}])) == [
        {"a": "b"},
        {"c": "d"},
    ]


def test_all_fields_exported() -> None:
    """Make sure that all the generated field classes are exported at the top-level"""
    fields = [
        f
        for f in dir(field)
        if isinstance(getattr(field, f), type)
        and issubclass(getattr(field, f), field.Field)
    ]
    all = dir(dsl)
    not_found = []
    for f in fields:
        if f not in all:
            not_found.append(f)
    assert not_found == []
