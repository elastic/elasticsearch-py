---
navigation_title: "Breaking changes"
---

# Elasticsearch Python Client breaking changes [elasticsearch-python-client-breaking-changes]
Breaking changes can impact your Elastic applications, potentially disrupting normal operations. Before you upgrade, carefully review the Elasticsearch Python Client breaking changes and take the necessary steps to mitigate any issues. To learn how to upgrade, check [Upgrade](docs-content://deploy-manage/upgrade.md).

% ## Next version [elasticsearch-python-client-nextversion-breaking-changes]

% ::::{dropdown} Title of breaking change
% Description of the breaking change.
% For more information, check [PR #](PR link).
% **Impact**<br> Impact of the breaking change.
% **Action**<br> Steps for mitigating deprecation impact.
% ::::

## 9.6.2 [elasticsearch-python-client-962-breaking-changes]

::::{dropdown} `OrjsonSerializer` was removed
`OrjsonSerializer` and the `orjson` extra are removed. orjson has no upstream fix (CVE-2026-111182, CVE-2026-111186, CVE-2026-111189, CVE-2026-120505, CVE-2026-120506). Confirmed affected releases are 3.13.0, 3.12.x, 3.11.x, and back to at least 3.10.6. The default serializer is still `JsonSerializer`. `MeteorjsonSerializer` is the optional fast serializer (`elasticsearch[meteorjson]`). This release requires `elastic-transport` 9.6.1.

**Impact**<br> Code that imports `OrjsonSerializer`, or installs `elasticsearch[orjson]`, fails. Requests that used the default serializer are unchanged.
**Action**<br> Drop the `orjson` extra. Use `JsonSerializer`, or install `elasticsearch[meteorjson]` and pass `MeteorjsonSerializer()`.
::::

## 9.6.1 [elasticsearch-python-client-961-breaking-changes]

::::{dropdown} Requests no longer time out after 10 seconds by default
`elastic-transport` 9.6.0 changes the default `request_timeout` from 10 seconds to `None`, so the client waits for as long as Elasticsearch takes to respond. Connecting to a node is still limited to 10 seconds. A `request_timeout` set on the client or through `.options()` behaves as before. The change applies as soon as `elastic-transport` 9.6.0 or later is installed. For more information, check [elastic-transport-python#323](https://github.com/elastic/elastic-transport-python/pull/323).

**Impact**<br> A request to a node that accepts the connection but never responds waits indefinitely instead of raising `ConnectionTimeout` after 10 seconds. With `retry_on_timeout=True`, such a request is no longer retried on another node, because it doesn't time out.

**Action**<br> Set `request_timeout` on the client or on the requests that need a limit. `Elasticsearch(..., request_timeout=10)` restores the previous behavior.
::::

## 9.6.0 [elasticsearch-python-client-960-breaking-changes]

::::{dropdown} `ssl_assert_fingerprint` pins the matching certificate
`elastic-transport` 9.4.3 pins the matching certificate as the only trust anchor. Signature and expiry stay checked. Hostname checks stay off unless `ssl_assert_hostname` is set. `Urllib3HttpNode` and `RequestsHttpNode` accept `True` or a hostname. `AiohttpHttpNode` accepts `True` or `False`. `verify_certs=False`, `ca_certs`, and `ssl_context` raise `ValueError`.

**Impact**<br> A pinned certificate that fails signature or expiry checks raises `TlsError`. A hostname string for `ssl_assert_hostname` raises `ValueError` on `AiohttpHttpNode`. `HttpxHttpNode` and `HttpxAsyncHttpNode` refuse the option.

**Action**<br> Pin the CA fingerprint Elasticsearch prints at startup. Restart the client when a pinned leaf rotates. Pass client certificates with `client_cert` and `client_key`, and the TLS version with `ssl_version`.
::::

## 9.2.0 [elasticsearch-python-client-920-breaking-changes]

::::{dropdown} DSL module is incompatible with Elasticsearch 9.0
Due to a change in [how Elasticsearch 9.2 returns vectors](https://www.elastic.co/search-labs/blog/elasticsearch-exclude-vectors-from-source), the DSL module in the Elasticsearch Python client 9.2.0 includes the `exclude_vectors` option in all search requests executed from a `Document` or `AsyncDocument` class. Because the `exclude_vectors` option does not exist in Elasticsearch 9.0, document queries issued with 9.2.0 or newer versions of the Elasticsearch Python client require a 9.1.0 or newer Elasticsearch server.
::::

## 9.0.0 [elasticsearch-python-client-900-breaking-changes]

::::{dropdown} Remove deprecated Elasticsearch() options
The `timeout`, `randomize_hosts`, `host_info_callback`, `sniffer_timeout`, `sniff_on_connection_fail` and `maxsize` parameters were deprecated in elasticsearch-py 8.0 and are now removed from `Elasticsearch.__init__()`.
For more information, check [PR #2840](https://github.com/elastic/elasticsearch-py/pull/2840).

**Impact**<br> These parameters were removed in favor of more descriptive versions. Using any of these parameters will prevent instantiating the Elasticsearch client.

**Action**<br> These parameters can be replaced as follows:
 * `timeout` is now `request_timeout`
 * `randomize_hosts` is now `randomize_nodes_in_pool`
 * `host_info_callback` is now `sniffed_node_callback`
 * `sniffer_timeout` is now `min_delay_between_sniffing`
 * `sniff_on_connection_fail` is now `sniff_on_node_failure`
 * `maxsize` is now `connections_per_node`
::::

::::{dropdown} Remove deprecated url_prefix and use_ssl host keys
When instantiating a new client, `hosts` can be specified as a dictionary. The `url_prefix` and `use_ssl` keys are no longer allowed.
For more information, check [PR #2797](https://github.com/elastic/elasticsearch-py/pull/2797).

**Impact**<br>
Using any of these parameters will prevent instantiating the Elasticsearch client.

**Action**<br>
The parameters can be replaced as follows:
 * `use_ssl` isn't needed, as a scheme is required since elasticsearch-py 8.0 (`http` or `https`)
 * `url_prefix` should be replaced with `path_prefix`, which is more descriptive. This functionality allows you to deploy Elasticsearch under a specific path, such as `http://host:port/path/to/elasticsearch`, instead of the default root path (`http://host:port/`)
::::

::::{dropdown} Remove APIs
Elasticsearch 9 removed the kNN search and Unfreeze index APIs.

**Action**<br>
 * The kNN search API has been replaced by the `knn` option in the search API since Elasticsearch 8.4.
 * The Unfreeze index API was deprecated in Elasticsearch 7.14 and has been removed in Elasticsearch 9.
 ::::
