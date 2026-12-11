---
name: code-review
description: Review elasticsearch-py changes for generated clients and sync/async drift.
---

Do not ask for a hand edit under `elasticsearch/_sync/client/` or `elasticsearch/_async/client/`. Those files are generated from `elastic/elasticsearch-specification`. Flag a manual edit. Send a spec bug upstream.

A behavior change in sync code needs the async counterpart. DSL async files are generated from sync by `nox -rs format`. A sync-only change is incomplete.

Tests live in `test_elasticsearch/`. Supported Python is 3.10 through 3.14.
