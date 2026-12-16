---
name: code-review
description: Review elasticsearch-py changes for generated clients and sync/async drift.
---

Do not ask for a hand edit under `elasticsearch/_sync/client/` or `elasticsearch/_async/client/`. Those files are generated from `elastic/elasticsearch-specification`. Flag a manual edit. Send a spec bug upstream.

A behavior change in sync code needs the async counterpart. DSL sync files are generated from `elasticsearch/dsl/_async/` by `utils/run-unasync-dsl.py` during `nox -rs format`. Edit the async DSL sources. A sync-only DSL edit is overwritten.

Tests live in `test_elasticsearch/`. Supported Python is 3.10 through 3.14.
