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

import pytest

from elasticsearch.dsl import E
from elasticsearch.esql import ESQL, and_, functions, not_, or_


def test_from():
    query = ESQL.from_("employees")
    assert query.render() == "FROM employees"

    query = ESQL.from_("<logs-{now/d}>")
    assert query.render() == "FROM <logs-{now/d}>"

    query = ESQL.from_("employees-00001", "other-employees-*")
    assert query.render() == "FROM employees-00001, other-employees-*"

    query = ESQL.from_("cluster_one:employees-00001", "cluster_two:other-employees-*")
    assert (
        query.render()
        == "FROM cluster_one:employees-00001, cluster_two:other-employees-*"
    )

    query = ESQL.from_("employees").metadata("_id")
    assert query.render() == "FROM employees METADATA _id"

    query = ESQL.from_('employees | WHERE name = "foo"')
    with pytest.raises(ValueError):
        query.render()


def test_row():
    query = ESQL.row(a=1, b="two", c=None)
    assert query.render() == 'ROW a = 1, b = "two", c = null'

    query = ESQL.row(a=[2, 1])
    assert query.render() == "ROW a = [2, 1]"

    query = ESQL.row(a=functions.round(1.23, 0))
    assert query.render() == "ROW a = ROUND(1.23, 0)"


def test_show():
    query = ESQL.show("INFO")
    assert query.render() == "SHOW INFO"


def test_ts():
    query = (
        ESQL.ts("metrics")
        .where("@timestamp >= now() - 1 day")
        .stats("SUM(AVG_OVER_TIME(memory_usage))")
        .by("host", "TBUCKET(1 hour)")
    )
    assert (
        query.render()
        == """TS metrics
| WHERE @timestamp >= now() - 1 day
| STATS SUM(AVG_OVER_TIME(memory_usage))
        BY host, TBUCKET(1 hour)"""
    )


def test_set():
    query = ESQL.from_("many_numbers").stats(sum="SUM(sv)").set(approximation=True)
    assert (
        query.render()
        == """SET approximation = true;
FROM many_numbers
| STATS sum = SUM(sv)"""
    )

    query = (
        ESQL.from_("many_numbers")
        .stats(median="MEDIAN(sv)")
        .set(approximation={"rows": 10000})
    )
    assert (
        query.render()
        == """SET approximation = {"rows": 10000};
FROM many_numbers
| STATS median = MEDIAN(sv)"""
    )

    query = ESQL.row(a=1).set(approximation=True)
    assert query.render() == "SET approximation = true;\nROW a = 1"
    query = ESQL.show("INFO").set(approximation=True)
    assert query.render() == "SET approximation = true;\nSHOW INFO"
    query = ESQL.ts("many_numbers").set(approximation=True)
    assert query.render() == "SET approximation = true;\nTS many_numbers"

    query = ESQL.from_("index").set(foo="bar", baz={"a": "b"}).set(qux=False)
    assert (
        query.render()
        == """SET foo = "bar", baz = {\"a\": \"b\"};
SET qux = false;
FROM index"""
    )


def test_change_point():
    query = (
        ESQL.row(key=list(range(1, 26)))
        .mv_expand("key")
        .eval(value=functions.case(E("key") < 13, 0, 42))
        .change_point("value")
        .on("key")
        .where("type IS NOT NULL")
    )
    assert (
        query.render()
        == """ROW key = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
| MV_EXPAND key
| EVAL value = CASE(key < 13, 0, 42)
| CHANGE_POINT value ON key
| WHERE type IS NOT NULL"""
    )


def test_completion():
    query = (
        ESQL.row(question="What is Elasticsearch?")
        .completion("question")
        .with_("test_completion_model")
        .keep("question", "completion")
    )
    assert (
        query.render()
        == """ROW question = "What is Elasticsearch?"
| COMPLETION question WITH {"inference_id": "test_completion_model"}
| KEEP question, completion"""
    )

    query = (
        ESQL.row(question="What is Elasticsearch?")
        .completion(answer=E("question"))
        .with_("test_completion_model")
        .keep("question", "answer")
    )
    assert (
        query.render()
        == """ROW question = "What is Elasticsearch?"
| COMPLETION answer = question WITH {"inference_id": "test_completion_model"}
| KEEP question, answer"""
    )

    query = (
        ESQL.from_("movies")
        .sort("rating DESC")
        .limit(10)
        .eval(
            prompt="""CONCAT(
      "Summarize this movie using the following information: \\n",
      "Title: ", title, "\\n",
      "Synopsis: ", synopsis, "\\n",
      "Actors: ", MV_CONCAT(actors, ", "), "\\n",
  )"""
        )
        .completion(summary="prompt")
        .with_("test_completion_model")
        .keep("title", "summary", "rating")
    )
    assert (
        query.render()
        == """FROM movies
| SORT rating DESC
| LIMIT 10
| EVAL prompt = CONCAT(
      "Summarize this movie using the following information: \\n",
      "Title: ", title, "\\n",
      "Synopsis: ", synopsis, "\\n",
      "Actors: ", MV_CONCAT(actors, ", "), "\\n",
  )
| COMPLETION summary = prompt WITH {"inference_id": "test_completion_model"}
| KEEP title, summary, rating"""
    )

    query = (
        ESQL.from_("movies")
        .sort("rating DESC")
        .limit(10)
        .eval(
            prompt=functions.concat(
                "Summarize this movie using the following information: \n",
                "Title: ",
                E("title"),
                "\n",
                "Synopsis: ",
                E("synopsis"),
                "\n",
                "Actors: ",
                functions.mv_concat(E("actors"), ", "),
                "\n",
            )
        )
        .completion(summary="prompt")
        .with_("test_completion_model")
        .keep("title", "summary", "rating")
    )
    assert (
        query.render()
        == """FROM movies
| SORT rating DESC
| LIMIT 10
| EVAL prompt = CONCAT("Summarize this movie using the following information: \\n", "Title: ", title, "\\n", "Synopsis: ", synopsis, "\\n", "Actors: ", MV_CONCAT(actors, ", "), "\\n")
| COMPLETION summary = prompt WITH {"inference_id": "test_completion_model"}
| KEEP title, summary, rating"""
    )


def test_dissect():
    query = (
        ESQL.row(a="2023-01-23T12:15:00.000Z - some text - 127.0.0.1")
        .dissect("a", "%{date} - %{msg} - %{ip}")
        .keep("date", "msg", "ip")
    )
    assert (
        query.render()
        == """ROW a = "2023-01-23T12:15:00.000Z - some text - 127.0.0.1"
| DISSECT a "%{date} - %{msg} - %{ip}"
| KEEP date, msg, ip"""
    )


def test_drop():
    query = ESQL.from_("employees").drop("height")
    assert query.render() == "FROM employees\n| DROP height"
    query = ESQL.from_("employees").drop("height*")
    assert query.render() == "FROM employees\n| DROP height*"


def test_enrich():
    query = ESQL.row(language_code="1").enrich("languages_policy")
    assert (
        query.render()
        == """ROW language_code = "1"
| ENRICH languages_policy"""
    )

    query = ESQL.row(language_code="1").enrich("languages_policy").on("a")
    assert (
        query.render()
        == """ROW language_code = "1"
| ENRICH languages_policy ON a"""
    )

    query = (
        ESQL.row(language_code="1")
        .enrich("languages_policy")
        .on("a")
        .with_(name="language_name")
    )
    assert (
        query.render()
        == """ROW language_code = "1"
| ENRICH languages_policy ON a WITH name = language_name"""
    )


def test_eval():
    query = (
        ESQL.from_("employees")
        .sort("emp_no")
        .keep("first_name", "last_name", "height")
        .eval(height_feet=E("height") * 3.281, height_cm=E("height") * 100)
    )
    assert (
        query.render()
        == """FROM employees
| SORT emp_no
| KEEP first_name, last_name, height
| EVAL height_feet = height * 3.281, height_cm = height * 100"""
    )

    query = (
        ESQL.from_("employees")
        .sort("emp_no")
        .keep("first_name", "last_name", "height")
        .eval(E("height") * 3.281)
    )
    assert (
        query.render()
        == """FROM employees
| SORT emp_no
| KEEP first_name, last_name, height
| EVAL height * 3.281"""
    )

    query = (
        ESQL.from_("employees")
        .eval("height * 3.281")
        .stats(avg_height_feet=functions.avg(E("`height * 3.281`")))
    )
    assert (
        query.render()
        == """FROM employees
| EVAL height * 3.281
| STATS avg_height_feet = AVG(`height * 3.281`)"""
    )


def test_fork():
    query = (
        ESQL.from_("employees")
        .fork(
            ESQL.branch().where(E("emp_no") == 10001),
            ESQL.branch().where("emp_no == 10002"),
        )
        .keep("emp_no", "_fork")
        .sort("emp_no")
    )
    assert (
        query.render()
        == """FROM employees
| FORK ( WHERE emp_no == 10001 )
       ( WHERE emp_no == 10002 )
| KEEP emp_no, _fork
| SORT emp_no"""
    )


def test_fuse():
    query = (
        ESQL.from_("books")
        .metadata("_id", "_index", "_score")
        .fork(
            ESQL.branch().where('title:"Shakespeare"').sort("_score DESC"),
            ESQL.branch().where('semantic_title:"Shakespeare"').sort("_score DESC"),
        )
        .fuse()
    )
    assert (
        query.render()
        == """FROM books METADATA _id, _index, _score
| FORK ( WHERE title:"Shakespeare" | SORT _score DESC )
       ( WHERE semantic_title:"Shakespeare" | SORT _score DESC )
| FUSE"""
    )

    query = (
        ESQL.from_("books")
        .metadata("_id", "_index", "_score")
        .fork(
            ESQL.branch().where('title:"Shakespeare"').sort("_score DESC"),
            ESQL.branch().where('semantic_title:"Shakespeare"').sort("_score DESC"),
        )
        .fuse("linear")
    )
    assert (
        query.render()
        == """FROM books METADATA _id, _index, _score
| FORK ( WHERE title:"Shakespeare" | SORT _score DESC )
       ( WHERE semantic_title:"Shakespeare" | SORT _score DESC )
| FUSE LINEAR"""
    )

    query = (
        ESQL.from_("books")
        .metadata("_id", "_index", "_score")
        .fork(
            ESQL.branch().where('title:"Shakespeare"').sort("_score DESC"),
            ESQL.branch().where('semantic_title:"Shakespeare"').sort("_score DESC"),
        )
        .fuse("linear")
        .by("title", "description")
    )
    assert (
        query.render()
        == """FROM books METADATA _id, _index, _score
| FORK ( WHERE title:"Shakespeare" | SORT _score DESC )
       ( WHERE semantic_title:"Shakespeare" | SORT _score DESC )
| FUSE LINEAR BY title BY description"""
    )

    query = (
        ESQL.from_("books")
        .metadata("_id", "_index", "_score")
        .fork(
            ESQL.branch().where('title:"Shakespeare"').sort("_score DESC"),
            ESQL.branch().where('semantic_title:"Shakespeare"').sort("_score DESC"),
        )
        .fuse("linear")
        .with_(normalizer="minmax")
    )
    assert (
        query.render()
        == """FROM books METADATA _id, _index, _score
| FORK ( WHERE title:"Shakespeare" | SORT _score DESC )
       ( WHERE semantic_title:"Shakespeare" | SORT _score DESC )
| FUSE LINEAR WITH {"normalizer": "minmax"}"""
    )


def test_grok():
    query = (
        ESQL.row(a="2023-01-23T12:15:00.000Z 127.0.0.1 some.email@foo.com 42")
        .grok(
            "a",
            "%{TIMESTAMP_ISO8601:date} %{IP:ip} %{EMAILADDRESS:email} %{NUMBER:num}",
        )
        .keep("date", "ip", "email", "num")
    )
    assert (
        query.render()
        == """ROW a = "2023-01-23T12:15:00.000Z 127.0.0.1 some.email@foo.com 42"
| GROK a "%{TIMESTAMP_ISO8601:date} %{IP:ip} %{EMAILADDRESS:email} %{NUMBER:num}"
| KEEP date, ip, email, num"""
    )

    query = (
        ESQL.row(a="2023-01-23T12:15:00.000Z 127.0.0.1 some.email@foo.com 42")
        .grok(
            "a",
            "%{TIMESTAMP_ISO8601:date} %{IP:ip} %{EMAILADDRESS:email} %{NUMBER:num:int}",
        )
        .keep("date", "ip", "email", "num")
        .eval(date=functions.to_datetime(E("date")))
    )
    assert (
        query.render()
        == """ROW a = "2023-01-23T12:15:00.000Z 127.0.0.1 some.email@foo.com 42"
| GROK a "%{TIMESTAMP_ISO8601:date} %{IP:ip} %{EMAILADDRESS:email} %{NUMBER:num:int}"
| KEEP date, ip, email, num
| EVAL date = TO_DATETIME(date)"""
    )

    query = (
        ESQL.from_("addresses")
        .keep("city.name", "zip_code")
        .grok("zip_code", "%{WORD:zip_parts} %{WORD:zip_parts}")
    )
    assert (
        query.render()
        == """FROM addresses
| KEEP city.name, zip_code
| GROK zip_code "%{WORD:zip_parts} %{WORD:zip_parts}\""""
    )


def test_inline_stats():
    query = (
        ESQL.from_("employees")
        .keep("emp_no", "languages", "salary")
        .inline_stats(max_salary=functions.max(E("salary")))
        .by("languages")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP emp_no, languages, salary
| INLINE STATS max_salary = MAX(salary)
               BY languages"""
    )

    query = (
        ESQL.from_("employees")
        .keep("emp_no", "languages", "salary")
        .inline_stats(max_salary=functions.max(E("salary")))
    )
    assert (
        query.render()
        == """FROM employees
| KEEP emp_no, languages, salary
| INLINE STATS max_salary = MAX(salary)"""
    )

    query = (
        ESQL.from_("employees")
        .where("still_hired")
        .keep("emp_no", "languages", "salary", "hire_date")
        .eval(tenure=functions.date_diff("year", E("hire_date"), "2025-09-18T00:00:00"))
        .drop("hire_date")
        .inline_stats(
            avg_salary=functions.avg(E("salary")),
            count=functions.count(E("*")),
        )
        .by("languages", "tenure")
    )
    assert (
        query.render()
        == """FROM employees
| WHERE still_hired
| KEEP emp_no, languages, salary, hire_date
| EVAL tenure = DATE_DIFF("year", hire_date, "2025-09-18T00:00:00")
| DROP hire_date
| INLINE STATS avg_salary = AVG(salary),
               count = COUNT(*)
               BY languages, tenure"""
    )

    query = (
        ESQL.from_("employees")
        .keep("emp_no", "salary")
        .inline_stats(
            avg_lt_50=functions.round(functions.avg(E("salary"))).where(
                E("salary") < 50000
            ),
            avg_lt_60=functions.round(functions.avg(E("salary"))).where(
                E("salary") >= 50000, E("salary") < 60000
            ),
            avg_gt_60=functions.round(functions.avg(E("salary"))).where(
                E("salary") >= 60000
            ),
        )
    )
    assert (
        query.render()
        == """FROM employees
| KEEP emp_no, salary
| INLINE STATS avg_lt_50 = ROUND(AVG(salary)) WHERE salary < 50000,
               avg_lt_60 = ROUND(AVG(salary)) WHERE (salary >= 50000) AND (salary < 60000),
               avg_gt_60 = ROUND(AVG(salary)) WHERE salary >= 60000"""
    )


def test_keep():
    query = ESQL.from_("employees").keep("emp_no", "first_name", "last_name", "height")
    assert (
        query.render() == "FROM employees\n| KEEP emp_no, first_name, last_name, height"
    )

    query = ESQL.from_("employees").keep("h*")
    assert query.render() == "FROM employees\n| KEEP h*"

    query = ESQL.from_("employees").keep("*", "first_name")
    assert query.render() == "FROM employees\n| KEEP *, first_name"


def test_limit():
    query = ESQL.from_("index").where(E("field") == "value").limit(1000)
    assert query.render() == 'FROM index\n| WHERE field == "value"\n| LIMIT 1000'

    query = (
        ESQL.from_("index").stats(functions.avg(E("field1"))).by("field2").limit(20000)
    )
    assert (
        query.render()
        == "FROM index\n| STATS AVG(field1)\n        BY field2\n| LIMIT 20000"
    )


def test_lookup_join():
    query = (
        ESQL.from_("firewall_logs")
        .lookup_join("threat_list")
        .on("source.IP")
        .where("threat_level IS NOT NULL")
    )
    assert (
        query.render()
        == """FROM firewall_logs
| LOOKUP JOIN threat_list ON source.IP
| WHERE threat_level IS NOT NULL"""
    )

    query = (
        ESQL.from_("system_metrics")
        .lookup_join("host_inventory")
        .on("host.name")
        .lookup_join("ownerships")
        .on("host.name")
    )
    assert (
        query.render()
        == """FROM system_metrics
| LOOKUP JOIN host_inventory ON host.name
| LOOKUP JOIN ownerships ON host.name"""
    )

    query = ESQL.from_("app_logs").lookup_join("service_owners").on("service_id")
    assert (
        query.render()
        == """FROM app_logs
| LOOKUP JOIN service_owners ON service_id"""
    )

    query = (
        ESQL.from_("employees")
        .eval(language_code="languages")
        .where(E("emp_no") >= 10091, E("emp_no") < 10094)
        .lookup_join("languages_lookup")
        .on("language_code")
    )
    assert (
        query.render()
        == """FROM employees
| EVAL language_code = languages
| WHERE emp_no >= 10091 AND emp_no < 10094
| LOOKUP JOIN languages_lookup ON language_code"""
    )


def test_metrics_info():
    query = ESQL.ts("k8s").metrics_info().sort("metric_name")
    assert (
        query.render()
        == """TS k8s
| METRICS_INFO
| SORT metric_name"""
    )

    query = ESQL.ts("k8s").where('cluster == "prod"').metrics_info().sort("metric_name")
    assert (
        query.render()
        == """TS k8s
| WHERE cluster == "prod"
| METRICS_INFO
| SORT metric_name"""
    )


def test_mmr():
    query = (
        ESQL.from_("mmr_text_vector_keyword")
        .sort("keyword_field")
        .limit(10)
        .mmr("text_vector")
        .mmr_limit(3)
        .drop("text_vector", "byte_vector", "bit_vector")
    )
    assert (
        query.render()
        == """FROM mmr_text_vector_keyword
| SORT keyword_field
| LIMIT 10
| MMR ON text_vector LIMIT 3
| DROP text_vector, byte_vector, bit_vector"""
    )

    query = (
        ESQL.from_("mmr_text_vector_keyword")
        .sort("keyword_field")
        .limit(10)
        .mmr("text_vector", [0.1, 0.2, 0.3])
        .mmr_limit(3)
        .with_(lambda_=0.1)
        .drop("text_vector", "byte_vector", "bit_vector")
    )
    assert (
        query.render()
        == """FROM mmr_text_vector_keyword
| SORT keyword_field
| LIMIT 10
| MMR [0.1, 0.2, 0.3] ON text_vector LIMIT 3 WITH {"lambda": 0.1}
| DROP text_vector, byte_vector, bit_vector"""
    )

    query = (
        ESQL.from_("dense_vector_text")
        .metadata("_score")
        .eval(
            query_embedding=functions.text_embedding(
                "be excellent to each other", "test_dense_inference"
            )
        )
        .where(functions.knn("text_embedding_field", "query_embedding"))
        .sort("_score DESC")
        .limit(10)
        .mmr(
            "text_embedding_field",
            functions.text_embedding(
                "be excellent to each other", "test_dense_inference"
            ),
        )
        .mmr_limit(3)
        .with_(lambda_=0.2)
        .keep("text_field", "query_embedding")
    )
    assert (
        query.render()
        == """FROM dense_vector_text METADATA _score
| EVAL query_embedding = TEXT_EMBEDDING("be excellent to each other", "test_dense_inference")
| WHERE KNN("text_embedding_field", "query_embedding")
| SORT _score DESC
| LIMIT 10
| MMR TEXT_EMBEDDING("be excellent to each other", "test_dense_inference") ON text_embedding_field LIMIT 3 WITH {"lambda": 0.2}
| KEEP text_field, query_embedding"""
    )


def test_mv_expand():
    query = ESQL.row(a=[1, 2, 3], b="b", j=["a", "b"]).mv_expand("a")
    assert (
        query.render()
        == """ROW a = [1, 2, 3], b = "b", j = ["a", "b"]
| MV_EXPAND a"""
    )


def test_registered_domain():
    query = ESQL.row(fqdn="www.example.co.uk").registered_domain(rd="fqdn").keep("rd.*")
    assert (
        query.render()
        == """ROW fqdn = "www.example.co.uk"
| REGISTERED_DOMAIN rd = fqdn
| KEEP rd.*"""
    )

    query = (
        ESQL.from_("web_logs")
        .registered_domain(rd="domain")
        .where('rd.registered_domain == "elastic.co"')
        .stats(functions.count("*"))
        .by("rd.subdomain")
    )
    assert (
        query.render()
        == """FROM web_logs
| REGISTERED_DOMAIN rd = domain
| WHERE rd.registered_domain == "elastic.co"
| STATS COUNT("*")
        BY rd.subdomain"""
    )


def test_rename():
    query = (
        ESQL.from_("employees")
        .keep("first_name", "last_name", "still_hired")
        .rename(still_hired="employed")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP first_name, last_name, still_hired
| RENAME still_hired AS employed"""
    )


def test_rerank():
    query = (
        ESQL.from_("books")
        .metadata("_score")
        .where('MATCH(description, "hobbit")')
        .sort("_score DESC")
        .limit(100)
        .rerank("hobbit")
        .on("description")
        .with_(inference_id="test_reranker")
        .limit(3)
        .keep("title", "_score")
    )
    assert (
        query.render()
        == """FROM books METADATA _score
| WHERE MATCH(description, "hobbit")
| SORT _score DESC
| LIMIT 100
| RERANK "hobbit" ON description WITH {"inference_id": "test_reranker"}
| LIMIT 3
| KEEP title, _score"""
    )

    query = (
        ESQL.from_("books")
        .metadata("_score")
        .where('MATCH(description, "hobbit") OR MATCH(author, "Tolkien")')
        .sort("_score DESC")
        .limit(100)
        .rerank(rerank_score="hobbit")
        .on("description", "author")
        .with_(inference_id="test_reranker")
        .sort("rerank_score")
        .limit(3)
        .keep("title", "_score", "rerank_score")
    )
    assert (
        query.render()
        == """FROM books METADATA _score
| WHERE MATCH(description, "hobbit") OR MATCH(author, "Tolkien")
| SORT _score DESC
| LIMIT 100
| RERANK rerank_score = "hobbit" ON description, author WITH {"inference_id": "test_reranker"}
| SORT rerank_score
| LIMIT 3
| KEEP title, _score, rerank_score"""
    )

    query = (
        ESQL.from_("books")
        .metadata("_score")
        .where('MATCH(description, "hobbit") OR MATCH(author, "Tolkien")')
        .sort("_score DESC")
        .limit(100)
        .rerank(rerank_score="hobbit")
        .on("description", "author")
        .with_(inference_id="test_reranker")
        .eval(original_score="_score", _score="rerank_score + original_score")
        .sort("_score")
        .limit(3)
        .keep("title", "original_score", "rerank_score", "_score")
    )
    assert (
        query.render()
        == """FROM books METADATA _score
| WHERE MATCH(description, "hobbit") OR MATCH(author, "Tolkien")
| SORT _score DESC
| LIMIT 100
| RERANK rerank_score = "hobbit" ON description, author WITH {"inference_id": "test_reranker"}
| EVAL original_score = _score, _score = rerank_score + original_score
| SORT _score
| LIMIT 3
| KEEP title, original_score, rerank_score, _score"""
    )


def test_sample():
    query = ESQL.from_("employees").keep("emp_no").sample(0.05)
    assert (
        query.render()
        == """FROM employees
| KEEP emp_no
| SAMPLE 0.05"""
    )


def test_sort():
    query = (
        ESQL.from_("employees").keep("first_name", "last_name", "height").sort("height")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP first_name, last_name, height
| SORT height"""
    )

    query = (
        ESQL.from_("employees")
        .keep("first_name", "last_name", "height")
        .sort("height DESC")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP first_name, last_name, height
| SORT height DESC"""
    )

    query = (
        ESQL.from_("employees")
        .keep("first_name", "last_name", "height")
        .sort("height DESC", "first_name ASC")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP first_name, last_name, height
| SORT height DESC, first_name ASC"""
    )

    query = (
        ESQL.from_("employees")
        .keep("first_name", "last_name", "height")
        .sort("first_name ASC NULLS FIRST")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP first_name, last_name, height
| SORT first_name ASC NULLS FIRST"""
    )


def test_sort_expression():
    query = ESQL.from_("employees").sort("ABS(salary) DESC", "my-field ASC")
    assert (
        query.render()
        == """FROM employees
| SORT ABS(salary) DESC, `my-field` ASC"""
    )


def test_sort_unnamed_stats_column():
    query = (
        ESQL.from_("employees").stats("COUNT(*)").by("department").sort("COUNT(*) DESC")
    )
    assert (
        query.render()
        == """FROM employees
| STATS COUNT(*)
        BY department
| SORT `COUNT(*)` DESC"""
    )


def test_sort_after_keep_uses_retained_expression():
    query = (
        ESQL.from_("employees")
        .stats(n="COUNT(*)")
        .by("ABS(salary)", "salary")
        .keep("salary")
        .sort("ABS(salary) DESC")
    )
    assert (
        query.render()
        == """FROM employees
| STATS n = COUNT(*)
        BY ABS(salary), salary
| KEEP salary
| SORT ABS(salary) DESC"""
    )


def test_sort_inline_stats_unnamed_column():
    query = ESQL.from_("employees").inline_stats("COUNT(*)").sort("COUNT(*) DESC")
    assert (
        query.render()
        == """FROM employees
| INLINE STATS COUNT(*)
| SORT `COUNT(*)` DESC"""
    )


def test_sort_keep_literal_aggregate_column():
    query = (
        ESQL.from_("employees")
        .stats("SUM([1,2])")
        .keep("SUM([1,2])")
        .sort("SUM([1,2]) DESC")
    )
    assert (
        query.render()
        == """FROM employees
| STATS SUM([1,2])
| KEEP `SUM([1,2])`
| SORT `SUM([1,2])` DESC"""
    )


def test_sort_after_drop_keeps_remaining_stats_column():
    query = (
        ESQL.from_("employees")
        .stats("COUNT(*)")
        .by("salary")
        .drop("salary")
        .sort("COUNT(*) DESC")
    )
    assert (
        query.render()
        == """FROM employees
| STATS COUNT(*)
        BY salary
| DROP salary
| SORT `COUNT(*)` DESC"""
    )


def test_sort_after_rename_keeps_stats_column():
    query = (
        ESQL.from_("employees")
        .stats("COUNT(*)")
        .by("salary")
        .rename(salary="pay")
        .sort("COUNT(*) DESC")
    )
    assert (
        query.render()
        == """FROM employees
| STATS COUNT(*)
        BY salary
| RENAME salary AS pay
| SORT `COUNT(*)` DESC"""
    )


def test_stats():
    query = (
        ESQL.from_("employees")
        .stats(count=functions.count(E("emp_no")))
        .by("languages")
        .sort("languages")
    )
    assert (
        query.render()
        == """FROM employees
| STATS count = COUNT(emp_no)
        BY languages
| SORT languages"""
    )

    query = ESQL.from_("employees").stats(avg_lang=functions.avg(E("languages")))
    assert (
        query.render()
        == """FROM employees
| STATS avg_lang = AVG(languages)"""
    )

    query = ESQL.from_("employees").stats(
        avg_lang=functions.avg(E("languages")), max_lang=functions.max(E("languages"))
    )
    assert (
        query.render()
        == """FROM employees
| STATS avg_lang = AVG(languages),
        max_lang = MAX(languages)"""
    )

    query = (
        ESQL.from_("employees")
        .stats(
            avg50s=functions.avg(E("salary")).where('birth_date < "1960-01-01"'),
            avg60s=functions.avg(E("salary")).where('birth_date >= "1960-01-01"'),
        )
        .by("gender")
        .sort("gender")
    )
    assert (
        query.render()
        == """FROM employees
| STATS avg50s = AVG(salary) WHERE birth_date < "1960-01-01",
        avg60s = AVG(salary) WHERE birth_date >= "1960-01-01"
        BY gender
| SORT gender"""
    )

    query = (
        ESQL.from_("employees")
        .eval(Ks="salary / 1000")
        .stats(
            under_40K=functions.count(E("*")).where("Ks < 40"),
            inbetween=functions.count(E("*")).where("40 <= Ks", "Ks < 60"),
            over_60K=functions.count(E("*")).where("60 <= Ks"),
            total=functions.count(E("*")),
        )
    )
    assert (
        query.render()
        == """FROM employees
| EVAL Ks = salary / 1000
| STATS under_40K = COUNT(*) WHERE Ks < 40,
        inbetween = COUNT(*) WHERE (40 <= Ks) AND (Ks < 60),
        over_60K = COUNT(*) WHERE 60 <= Ks,
        total = COUNT(*)"""
    )

    query = (
        ESQL.row(i=1, a=["a", "b"]).stats(functions.min(E("i"))).by("a").sort("a ASC")
    )
    assert (
        query.render()
        == 'ROW i = 1, a = ["a", "b"]\n| STATS MIN(i)\n        BY a\n| SORT a ASC'
    )

    query = (
        ESQL.from_("employees")
        .eval(hired=functions.date_format(E("hire_date"), "yyyy"))
        .stats(avg_salary=functions.avg(E("salary")))
        .by("hired", "languages.long")
        .eval(avg_salary=functions.round(E("avg_salary")))
        .sort("hired", "languages.long")
    )
    assert (
        query.render()
        == """FROM employees
| EVAL hired = DATE_FORMAT("yyyy", hire_date)
| STATS avg_salary = AVG(salary)
        BY hired, languages.long
| EVAL avg_salary = ROUND(avg_salary)
| SORT hired, languages.long"""
    )


def test_ts_info():
    query = ESQL.ts("k8s").ts_info().sort("metric_name", "dimensions")
    assert (
        query.render()
        == """TS k8s
| TS_INFO
| SORT metric_name, dimensions"""
    )

    query = (
        ESQL.ts("k8s")
        .where('cluster == "prod"')
        .ts_info()
        .sort("metric_name", "dimensions")
    )
    assert (
        query.render()
        == """TS k8s
| WHERE cluster == "prod"
| TS_INFO
| SORT metric_name, dimensions"""
    )


def test_uri_parts():
    query = (
        ESQL.row(
            uri="http://myusername:mypassword@www.example.com:80/foo.gif?key1=val1&key2=val2#fragment"
        )
        .uri_parts(parts="uri")
        .keep("parts.*")
    )
    assert (
        query.render()
        == """ROW uri = "http://myusername:mypassword@www.example.com:80/foo.gif?key1=val1&key2=val2#fragment"
| URI_PARTS parts = uri
| KEEP parts.*"""
    )

    query = (
        ESQL.from_("web_logs")
        .uri_parts(p="uri")
        .where('p.domain == "www.example.com"')
        .stats(functions.count(E("*")))
        .by("p.path")
    )
    assert (
        query.render()
        == """FROM web_logs
| URI_PARTS p = uri
| WHERE p.domain == "www.example.com"
| STATS COUNT(*)
        BY p.path"""
    )


def test_user_agent():
    query = (
        ESQL.row(
            input="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_2) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/33.0.1750.149 Safari/537.36"
        )
        .user_agent(ua="input")
        .with_(extract_device_type=True)
        .keep("ua.*")
    )
    assert (
        query.render()
        == """ROW input = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_2) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/33.0.1750.149 Safari/537.36"
| USER_AGENT ua = input WITH {"extract_device_type": true}
| KEEP ua.*"""
    )

    query = (
        ESQL.row(
            input="Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15"
        )
        .user_agent(ua="input")
        .with_(properties=["name", "version", "device"], extract_device_type=True)
        .keep("ua.*")
    )
    assert (
        query.render()
        == """ROW input = "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15"
| USER_AGENT ua = input WITH {"properties": ["name", "version", "device"], "extract_device_type": true}
| KEEP ua.*"""
    )


def test_where():
    query = (
        ESQL.from_("employees")
        .keep("first_name", "last_name", "still_hired")
        .where("still_hired == true")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP first_name, last_name, still_hired
| WHERE still_hired == true"""
    )

    query = ESQL.from_("sample_data").where("@timestamp > NOW() - 1 hour")
    assert (
        query.render()
        == """FROM sample_data
| WHERE @timestamp > NOW() - 1 hour"""
    )

    query = (
        ESQL.from_("employees")
        .keep("first_name", "last_name", "height")
        .where("LENGTH(first_name) < 4")
    )
    assert (
        query.render()
        == """FROM employees
| KEEP first_name, last_name, height
| WHERE LENGTH(first_name) < 4"""
    )


def test_and_operator():
    query = ESQL.from_("index").where(
        and_(E("age") > 30, E("age") < 40, E("name").is_not_null())
    )
    assert (
        query.render()
        == """FROM index
| WHERE (age > 30) AND (age < 40) AND (name IS NOT NULL)"""
    )


def test_or_operator():
    query = ESQL.from_("index").where(
        or_(E("age") < 30, E("age") > 40, E("name").is_null())
    )
    assert (
        query.render()
        == """FROM index
| WHERE (age < 30) OR (age > 40) OR (name IS NULL)"""
    )


def test_not_operator():
    query = ESQL.from_("index").where(not_(E("age") > 40))
    assert (
        query.render()
        == """FROM index
| WHERE NOT (age > 40)"""
    )


def test_in_operator():
    query = ESQL.row(a=1, b=4, c=3).where((E("c") - E("a")).in_(3, E("b") / 2, "a"))
    assert (
        query.render()
        == """ROW a = 1, b = 4, c = 3
| WHERE c - a IN (3, b / 2, a)"""
    )


def test_like_operator():
    query = (
        ESQL.from_("employees")
        .where(E("first_name").like("?b*"))
        .keep("first_name", "last_name")
    )
    assert (
        query.render()
        == """FROM employees
| WHERE first_name LIKE "?b*"
| KEEP first_name, last_name"""
    )

    query = ESQL.row(message="foo * bar").where(E("message").like("foo \\* bar"))
    assert (
        query.render()
        == """ROW message = "foo * bar"
| WHERE message LIKE "foo \\\\* bar\""""
    )

    query = ESQL.row(message="foobar").where(E("message").like("foo*", "bar?"))
    assert (
        query.render()
        == """ROW message = "foobar"
| WHERE message LIKE ("foo*", "bar?")"""
    )


def test_rlike_operator():
    query = (
        ESQL.from_("employees")
        .where(E("first_name").rlike(".leja*"))
        .keep("first_name", "last_name")
    )
    assert (
        query.render()
        == """FROM employees
| WHERE first_name RLIKE ".leja*"
| KEEP first_name, last_name"""
    )

    query = ESQL.row(message="foo ( bar").where(E("message").rlike("foo \\( bar"))
    assert (
        query.render()
        == """ROW message = "foo ( bar"
| WHERE message RLIKE "foo \\\\( bar\""""
    )

    query = ESQL.row(message="foobar").where(E("message").rlike("foo.*", "bar."))
    assert (
        query.render()
        == """ROW message = "foobar"
| WHERE message RLIKE ("foo.*", "bar.")"""
    )


def test_match_operator():
    query = ESQL.from_("books").where(E("author").match("Faulkner"))
    assert (
        query.render()
        == """FROM books
| WHERE author:"Faulkner\""""
    )


def test_parameters():
    query = ESQL.from_("employees").where("name == ?")
    assert query.render() == "FROM employees\n| WHERE name == ?"

    query = ESQL.from_("employees").where(E("name") == E("?"))
    assert query.render() == "FROM employees\n| WHERE name == ?"
