import asyncio
from types import SimpleNamespace

import pytest
from elastic_transport import ApiResponseMeta

from elasticsearch import BadRequestError
from elasticsearch.helpers.vectorstore import (
    AsyncBM25Strategy,
    AsyncVectorStore,
    BM25Strategy,
    VectorStore,
)


def _meta(status):
    return ApiResponseMeta(
        status=status, http_version="1.1", headers={}, duration=0.0, node=None
    )


def _already_exists_error():
    return BadRequestError(
        message="resource_already_exists_exception",
        meta=_meta(400),
        body={
            "error": {
                "root_cause": [
                    {
                        "type": "resource_already_exists_exception",
                        "reason": "index [test] already exists",
                    }
                ],
                "type": "resource_already_exists_exception",
                "reason": "index [test] already exists",
            },
            "status": 400,
        },
    )


def _other_bad_request_error():
    return BadRequestError(
        message="mapper_parsing_exception",
        meta=_meta(400),
        body={
            "error": {"type": "mapper_parsing_exception", "reason": "failed"},
            "status": 400,
        },
    )


class _FakeIndices:
    def __init__(self, create_error=None):
        self.create_error = create_error
        self.created = []

    def exists(self, index):
        return SimpleNamespace(meta=_meta(404))

    def create(self, **kwargs):
        self.created.append(kwargs)
        if self.create_error is not None:
            raise self.create_error


class _FakeClient:
    def __init__(self, indices):
        self.indices = indices

    def options(self, **kwargs):
        return self


class _FakeAsyncIndices:
    def __init__(self, create_error=None):
        self.create_error = create_error
        self.created = []

    async def exists(self, index):
        return SimpleNamespace(meta=_meta(404))

    async def create(self, **kwargs):
        self.created.append(kwargs)
        if self.create_error is not None:
            raise self.create_error


class _FakeAsyncClient(_FakeClient):
    pass


def _make_store(indices):
    return VectorStore(
        client=_FakeClient(indices), index="test", retrieval_strategy=BM25Strategy()
    )


def test_create_index_race_treats_already_exists_as_success():
    indices = _FakeIndices(create_error=_already_exists_error())

    _make_store(indices)._create_index_if_not_exists()

    assert len(indices.created) == 1


def test_create_index_other_bad_request_raises():
    indices = _FakeIndices(create_error=_other_bad_request_error())

    with pytest.raises(BadRequestError):
        _make_store(indices)._create_index_if_not_exists()


def test_async_create_index_race_treats_already_exists_as_success():
    indices = _FakeAsyncIndices(create_error=_already_exists_error())

    async def run():
        store = AsyncVectorStore(
            client=_FakeAsyncClient(indices),
            index="test",
            retrieval_strategy=AsyncBM25Strategy(),
        )
        await store._create_index_if_not_exists()

    asyncio.run(run())

    assert len(indices.created) == 1


def test_async_create_index_other_bad_request_raises():
    indices = _FakeAsyncIndices(create_error=_other_bad_request_error())

    async def run():
        store = AsyncVectorStore(
            client=_FakeAsyncClient(indices),
            index="test",
            retrieval_strategy=AsyncBM25Strategy(),
        )
        await store._create_index_if_not_exists()

    with pytest.raises(BadRequestError):
        asyncio.run(run())
