#  Licensed to Elasticsearch B.V. under one or more contributor
#  license agreements. See the NOTICE file distributed with
#  this work for additional information regarding copyright
#  ownership. Elasticsearch B.V. licenses this file to You under
#  the Apache License, Version 2.0 (the "License"); you may
#  not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#  http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing,
#  software distributed under the License is distributed on an
#  "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
#  KIND, either express or implied.  See the License for the
#  specific language governing permissions and limitations
#  under the License.

"""Regression tests for memory growth when creating and closing many
AsyncElasticsearch clients (#2478).

These tests pin down the client-side resource lifecycle: after close() the
transport must have released every node-level resource (HTTP sessions) and the
client/transport objects must be garbage-collectable once the application drops
its references. If close() ever leaks a reference chain, creating clients in a
request loop accumulates transports, sessions and event loops until the process
runs out of memory.
"""

import gc
import weakref

import pytest

from elasticsearch import AsyncElasticsearch


@pytest.fixture
def anyio_backend():
    """Restrict @pytest.mark.anyio runs to asyncio: these tests exercise
    aiohttp sessions, which only exist on the asyncio backend (review
    comment on PR #3676)."""
    return "asyncio"


@pytest.fixture
def es():
    """A client against a local address; no request is ever performed here."""
    client = AsyncElasticsearch("http://localhost:19200")
    yield client
    # never reached on the paths that close the client themselves


@pytest.mark.anyio
async def test_close_releases_all_node_sessions(es):
    # Open a session on every pooled node the way a real request would.
    for node in es.transport.node_pool.all():
        await node._ensure_pinned(timeout=1.0)
        assert node.session is not None

    await es.close()

    for node in es.transport.node_pool.all():
        assert node.session is None, (
            "close() left an aiohttp session open on %r; an unclosed session "
            "keeps its connector, SSL contexts and event loop alive and is "
            "reported by aiohttp as 'Unclosed client session'" % node
        )


@pytest.mark.anyio
async def test_closed_client_is_garbage_collectable():
    # Mimics the #2478 repro: build a client, use it, close it, drop it.
    es = AsyncElasticsearch("http://localhost:19200")
    transport_ref = weakref.ref(es.transport)
    for node in es.transport.node_pool.all():
        await node._ensure_pinned(timeout=1.0)

    await es.close()
    del es
    gc.collect()

    assert transport_ref() is None, (
        "transport survived close() + collection: creating clients in a loop "
        "would retain every transport ever created (#2478)"
    )


@pytest.mark.anyio
async def test_close_is_idempotent():
    # The close()/__aexit__ ordering must tolerate being called twice
    # (explicit close() inside 'async with', or close() after __aexit__).
    es = AsyncElasticsearch("http://localhost:19200")
    await es.close()
    await es.close()  # must not raise
    async with es:
        pass
    await es.close()  # still must not raise