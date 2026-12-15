---
mapped_pages:
  - https://www.elastic.co/guide/en/elasticsearch/client/python-api/current/config.html
navigation_title: Configuration
---

# Python client configuration for {{es}} [config]

This page contains information about the most important configuration options of the Python {{es}} client.


## TLS/SSL [tls-and-ssl]

The options in this section can only be used when the node is configured for HTTPS. An error will be raised if using these options with an HTTP node.


### Verifying server certificates [_verifying_server_certificates]

The typical route to verify a cluster certificate is via a "CA bundle" which can be specified via the `ca_certs` parameter. If no options are given and the [certifi package](https://github.com/certifi/python-certifi) is installed then certifi’s CA bundle is used by default.

If you have your own CA bundle to use you can configure via the `ca_certs` parameter:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    "https://...",
    ca_certs="/path/to/certs.pem"
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    "https://...",
    ca_certs="/path/to/certs.pem"
)
```
:::

::::

`ssl_assert_fingerprint` pins the matching certificate as the only trust anchor. Signature and expiry stay checked. Hostname checks stay off unless `ssl_assert_hostname` is set. `Urllib3HttpNode` and `RequestsHttpNode` accept `True` or a hostname. `AiohttpHttpNode`, the default for `AsyncElasticsearch`, accepts `True` or `False`, and a hostname string raises `ValueError`. Pin the CA fingerprint Elasticsearch prints at startup. The pin is taken on the first request and kept, so restart the client when a pinned leaf rotates. `verify_certs=False` and `ca_certs` raise `ValueError` with this option. `HttpxHttpNode` and `HttpxAsyncHttpNode` refuse the option.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    "https://...",
    ssl_assert_fingerprint=(
        "315f5bdb76d078c43b8ac0064e4a0164612b1fce77c869345bfc94c75894edd3"
    )
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    "https://...",
    ssl_assert_fingerprint=(
        "315f5bdb76d078c43b8ac0064e4a0164612b1fce77c869345bfc94c75894edd3"
    )
)
```
:::

::::

To disable certificate verification use the `verify_certs=False` parameter. This option should be avoided in production, instead use the other options to verify the clusters' certificate. It raises `ValueError` when combined with `ssl_assert_fingerprint`.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    "https://...",
    verify_certs=False
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    "https://...",
    verify_certs=False
)
```
:::

::::

### TLS versions [_tls_versions]

Configuring the minimum TLS version to connect to is done via the `ssl_version` parameter. By default this is set to a minimum value of TLSv1.2. Use the `ssl.TLSVersion` enumeration to specify versions.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
import ssl

client = Elasticsearch(
    ...,
    ssl_version=ssl.TLSVersion.TLSv1_2
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
import ssl

client = AsyncElasticsearch(
    ...,
    ssl_version=ssl.TLSVersion.TLSv1_2
)
```
:::

::::

### Client TLS certificate authentication [_client_tls_certificate_authentication]

Elasticsearch can be configured to authenticate clients via TLS client certificates. Client certificate and keys can be configured via the `client_cert` and `client_key` parameters:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    client_cert="/path/to/cert.pem",
    client_key="/path/to/key.pem",
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    client_cert="/path/to/cert.pem",
    client_key="/path/to/key.pem",
)
```
:::

::::

### Using an SSLContext [_using_an_sslcontext]

For advanced users an `ssl.SSLContext` object can be used for configuring TLS via the `ssl_context` parameter. The `ssl_context` parameter can’t be combined with any other TLS options. With `ssl_assert_fingerprint`, pass `client_cert`, `client_key`, and `ssl_version` instead.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
import ssl

# Create and configure an SSLContext
ctx = ssl.create_default_context()
ctx.load_verify_locations(...)

client = Elasticsearch(
    ...,
    ssl_context=ctx
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
import ssl

# Create and configure an SSLContext
ctx = ssl.create_default_context()
ctx.load_verify_locations(...)

client = AsyncElasticsearch(
    ...,
    ssl_context=ctx
)
```
:::

::::

## HTTP compression [compression]

Compression of HTTP request and response bodies can be enabled with the `http_compress` parameter. If enabled then HTTP request bodies will be compressed with `gzip` and HTTP responses will include the `Accept-Encoding: gzip` HTTP header. By default compression is disabled.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    http_compress=True  # Enable compression!
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    http_compress=True  # Enable compression!
)
```
:::

::::

HTTP compression is recommended to be enabled when requests are traversing the network. Compression is automatically enabled when connecting to Elastic Cloud.

Request bodies are compressed at gzip's default level, 9. Set `http_compress_level` to an integer from 0 to 9 to change it: lower levels use less CPU but produce larger bodies. It only applies when `http_compress` is enabled.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    http_compress=True,
    http_compress_level=1  # Fastest compression
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    http_compress=True,
    http_compress_level=1  # Fastest compression
)
```
:::

::::


## Request timeouts [timeouts]

By default, requests don't time out: the client waits for as long as {{es}} takes to respond. Connecting to a node is still limited to 10 seconds, so an unreachable node fails fast instead of waiting on the operating system.

To limit how long a request can take, set the `request_timeout` parameter to a number of seconds. It can be passed via the client constructor or the client `.options()` method. When the request times out the node will raise a `ConnectionTimeout` exception which can trigger retries.

Setting `request_timeout` to `None` restores the default behavior.

::::{note}
Before `elastic-transport` 9.6.0, requests timed out after 10 seconds by default.
::::

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    request_timeout=10  # 10 second timeout
)

# Search request will timeout in 5 seconds
client.options(request_timeout=5).search(...)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    request_timeout=10  # 10 second timeout
)

async def example():
    # Search request will timeout in 5 seconds
    await client.options(request_timeout=5).search(...)
```
:::

::::

### API and server timeouts [_api_and_server_timeouts]

There are API-level timeouts to take into consideration when making requests which can cause the request to timeout on server-side rather than client-side. You may need to configure both a transport and API level timeout for long running operations.

In the example below there are three different configurable timeouts for the `cluster.health` API all with different meanings for the request:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client.options(
    # Amount of time to wait for an HTTP response to start.
    request_timeout=30
).cluster.health(
    # Amount of time to wait to collect info on all nodes.
    timeout=30,
    # Amount of time to wait for info from the master node.
    master_timeout=10,
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
async def example():
    await client.options(
        # Amount of time to wait for an HTTP response to start.
        request_timeout=30
    ).cluster.health(
        # Amount of time to wait to collect info on all nodes.
        timeout=30,
        # Amount of time to wait for info from the master node.
        master_timeout=10,
    )
```
:::

::::

## Retries [retries]

Requests can be retried if they don’t return with a successful response. This provides a way for requests to be resilient against transient failures or overloaded nodes.

The maximum number of retries per request can be configured via the `max_retries` parameter. Setting this parameter to 0 disables retries. This parameter can be set in the client constructor or per-request via the client `.options()` method:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    max_retries=5
)

# For this API request we disable retries with 'max_retries=0'
client.options(max_retries=0).index(
    index="blogs",
    document={
        "title": "..."
    }
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    max_retries=5
)

async def example():
    # For this API request we disable retries with 'max_retries=0'
    await client.options(max_retries=0).index(
        index="blogs",
        document={
            "title": "..."
        }
)
```
:::

::::

### Retrying on connection errors and timeouts [_retrying_on_connection_errors_and_timeouts]

Connection errors are automatically retried if retries are enabled. Retrying requests on connection timeouts can be enabled or disabled via the `retry_on_timeout` parameter. A request only times out if a [request timeout](#timeouts) is set, or if connecting to the node takes more than 10 seconds.

The `retry_on_timeout` parameter can be set on the client constructor or via the client `.options()` method:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    retry_on_timeout=True
)
client.options(retry_on_timeout=False).info()
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    retry_on_timeout=True
)

async def example():
    await client.options(retry_on_timeout=False).info()
```
:::

::::

### Retrying status codes [_retrying_status_codes]

By default if retries are enabled `retry_on_status` is set to `(429, 502, 503, 504)`. This parameter can be set on the client constructor or via the client `.options()` method. Setting this value to `()` will disable the default behavior.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    retry_on_status=()
)

# Retry this API on '500 Internal Error' statuses
client.options(retry_on_status=[500]).index(
    index="blogs",
    document={
        "title": "..."
    }
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    retry_on_status=()
)

async def example():
    # Retry this API on '500 Internal Error' statuses
    await client.options(retry_on_status=[500]).index(
        index="blogs",
        document={
            "title": "..."
        }
)
```
:::

::::

### Exponential backoff [_exponential_backoff]

By default, retries are executed in quick succession, without any pause between them.
If desired, the client can be configured to use an exponential backoff strategy that
spaces out the retries to give the server more time to recover from a transient
failure.

The exponential backoff algorithm used by the client is called "Equal Jitter." It is
described in detail in the [Exponential Backoff And Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) article, published in the AWS
Architecture blog.

Exponential backoff delays between retries are configured with the `retry_backoff_base`
and `retry_backoff_cap` arguments. As with other configuration options, these can be
given in the client's constructor to be used in all calls made with the client, or
passed in the client's `.options()` method for use only with specific calls.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    max_retries=5,
    retry_backoff_base=1,
    retry_backoff_cap=20,
)
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    max_retries=5,
    retry_backoff_base=1,
    retry_backoff_cap=20,
)
```
:::

::::

The `retry_backoff_base` and `retry_backoff_cap` arguments are of type float, and
given in seconds. They control the starting delay configuration and the maximum
allowed delay respectively.

The default for these two arguments is 0, which effectively turns off the backoff
strategy. Both arguments must be greater than 0 for delays between retries to be
used.

The `retry_backoff_base` argument determines the maximum possible delay before the
first retry attempt, with the actual delay reduced from that by a randomly generated
amount (the "jitter"). In successive retry attempts, the base value is grown
exponentially, so that with each retry attempt the pauses get longer.

The `retry_backoff_cap` argument prevents the exponential growth of
`retry_backoff_base` from making the pauses extremely large when too many retries
need to be attempted.

In the preceding example, the first retry attempt is going to be issued after a pause
of no more than 1 second. For a second retry attempt the pause is going to be up
to 2 seconds. The follow up retries will be capped at 4, 8 and 16 seconds. If more
retries are needed after that, then they'll all be 20 seconds or less, and this will
continue until the call succeeds or the maximum number of retries is reached.

For more details about the "Equal Jitter" algorithm, consult the blog article
linked above.

### Ignoring status codes [_ignoring_status_codes]

By default an `ApiError` exception will be raised for any non-2XX HTTP requests that exhaust retries, if any. If you’re expecting an HTTP error from the API but aren’t interested in raising an exception you can use the `ignore_status` parameter via the client `.options()` method.

A good example where this is useful is setting up or cleaning up resources in a cluster in a robust way:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(...)

# API request is robust against the index not existing:
resp = client.options(ignore_status=404).indices.delete(index="delete-this")
resp.meta.status  # Can be either '2XX' or '404'

# API request is robust against the index already existing:
resp = client.options(ignore_status=[400]).indices.create(
    index="create-this",
    mapping={
        "properties": {"field": {"type": "integer"}}
    }
)
resp.meta.status  # Can be either '2XX' or '400'
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(...)

async def example():
    # API request is robust against the index not existing:
    resp = await client.options(ignore_status=404).indices.delete(index="delete-this")
    resp.meta.status  # Can be either '2XX' or '404'

    # API request is robust against the index already existing:
    resp = await client.options(ignore_status=[400]).indices.create(
        index="create-this",
        mapping={
            "properties": {"field": {"type": "integer"}}
        }
    )
    resp.meta.status  # Can be either '2XX' or '400'
```
:::

::::

When using the `ignore_status` parameter the error response will be returned serialized like a non-error response. In these cases it can be useful to inspect the HTTP status of the response. To do this you can inspect the `resp.meta.status`.


## Sniffing for new nodes [sniffing]

Additional nodes can be discovered by a process called "sniffing" where the client will query the cluster for more nodes that can handle requests.

Sniffing can happen at three different times: on client instantiation, before requests, and on a node failure. These three behaviors can be enabled and disabled with the `sniff_on_start`, `sniff_before_requests`, and `sniff_on_node_failure` parameters.

::::{important}
When using an HTTP load balancer or proxy you cannot use sniffing functionality as the cluster would supply the client with IP addresses to directly connect to the cluster, circumventing the load balancer. Depending on your configuration this might be something you don’t want or break completely.
::::



### Waiting between sniffing attempts [_waiting_between_sniffing_attempts]

To avoid needlessly sniffing too often there is a delay between attempts to discover new nodes. This value can be controlled via the `min_delay_between_sniffing` parameter.


### Filtering nodes which are sniffed [_filtering_nodes_which_are_sniffed]

By default nodes which are marked with only a `master` role will not be used. To change the behavior the parameter `sniffed_node_callback` can be used. To mark a sniffed node not to be added to the node pool return `None` from the `sniffed_node_callback`, otherwise return a `NodeConfig` instance.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
from typing import Optional, Dict, Any
from elastic_transport import NodeConfig
from elasticsearch import Elasticsearch

def filter_master_eligible_nodes(
    node_info: Dict[str, Any],
    node_config: NodeConfig
) -> Optional[NodeConfig]:
    # This callback ignores all nodes that are master eligible
    # instead of master-only nodes (default behavior)
    if "master" in node_info.get("roles", ()):
        return None
    return node_config

client = Elasticsearch(
    "https://localhost:9200",
    sniffed_node_callback=filter_master_eligible_nodes
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
from typing import Optional, Dict, Any
from elastic_transport import NodeConfig
from elasticsearch import AsyncElasticsearch

def filter_master_eligible_nodes(
    node_info: Dict[str, Any],
    node_config: NodeConfig
) -> Optional[NodeConfig]:
    # This callback ignores all nodes that are master eligible
    # instead of master-only nodes (default behavior)
    if "master" in node_info.get("roles", ()):
        return None
    return node_config

client = AsyncElasticsearch(
    "https://localhost:9200",
    sniffed_node_callback=filter_master_eligible_nodes
)
```
:::

::::

The `node_info` parameter is part of the response from the `nodes.info()` API, below is an example of what that object looks like:

```json
{
  "name": "SRZpKFZ",
  "transport_address": "127.0.0.1:9300",
  "host": "127.0.0.1",
  "ip": "127.0.0.1",
  "version": "5.0.0",
  "build_hash": "253032b",
  "roles": ["master", "data", "ingest"],
  "http": {
    "bound_address": ["[fe80::1]:9200", "[::1]:9200", "127.0.0.1:9200"],
    "publish_address": "1.1.1.1:123",
    "max_content_length_in_bytes": 104857600
  }
}
```


## Node Pool [node-pool]


### Selecting a node from the pool [_selecting_a_node_from_the_pool]

You can specify a node selector pattern via the `node_selector_class` parameter. The supported values are `round_robin` and `random`. Default is `round_robin`.

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    node_selector_class="round_robin"
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    node_selector_class="round_robin"
)
```
:::

::::

Custom selectors are also supported:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
from elastic_transport import NodeSelector

class CustomSelector(NodeSelector):
    def select(nodes): ...

client = Elasticsearch(
    ...,
    node_selector_class=CustomSelector
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
from elastic_transport import NodeSelector

class CustomSelector(NodeSelector):
    def select(nodes): ...

client = AsyncElasticsearch(
    ...,
    node_selector_class=CustomSelector
)
```
:::

::::

### Marking nodes dead and alive [_marking_nodes_dead_and_alive]

Individual nodes of Elasticsearch can have transient connectivity or load issues which may make them unable to service requests. To combat this the pool of nodes will detect when a node isn’t able to service requests due to transport or API errors.

After a node has been timed out it will be moved back to the set of "alive" nodes but only after the node returns a successful response will the node be marked as "alive" in terms of consecutive errors.

The `dead_node_backoff_factor` and `max_dead_node_backoff` parameters can be used to configure how long the node pool will put the node into timeout with each consecutive failure. Both parameters use a unit of seconds.

The calculation is equal to `min(dead_node_backoff_factor * (2 ** (consecutive_failures - 1)), max_dead_node_backoff)`.


## Serializers [serializer]

Serializers transform bytes on the wire into native Python objects and vice-versa. By default the client ships with serializers for `application/json`, `application/x-ndjson`, `text/*`, `application/vnd.apache.arrow.stream` and `application/mapbox-vector-tile`.

You can define custom serializers via the `serializers` parameter:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
from elasticsearch import Elasticsearch, JsonSerializer

class JsonSetSerializer(JsonSerializer):
    """Custom JSON serializer that handles Python sets"""
    def default(self, data: Any) -> Any:
        if isinstance(data, set):
            return list(data)
        return super().default(data)

client = Elasticsearch(
    ...,
    # Serializers are a mapping of 'mimetype' to Serializer class.
    serializers={"application/json": JsonSetSerializer()}
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
from elasticsearch import AsyncElasticsearch, JsonSerializer

class JsonSetSerializer(JsonSerializer):
    """Custom JSON serializer that handles Python sets"""
    def default(self, data: Any) -> Any:
        if isinstance(data, set):
            return list(data)
        return super().default(data)

client = AsyncElasticsearch(
    ...,
    # Serializers are a mapping of 'mimetype' to Serializer class.
    serializers={"application/json": JsonSetSerializer()}
)
```
:::

::::

`MeteorjsonSerializer` is optional. It is faster on large JSON, especially numpy vectors. `meteorjson` writes `NaN` and `Infinity` as JSON `null`. This serializer raises `SerializationError` for those values before the request is sent. A JSON `null` stays `null`. `JsonSerializer` still writes the `NaN` token, and Elasticsearch rejects that request. Install it with the `meteorjson` extra:

```sh
$ python -m pip install elasticsearch[meteorjson]
```

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
from elasticsearch import Elasticsearch, MeteorjsonSerializer

es = Elasticsearch(
    ...,
    serializer=MeteorjsonSerializer()
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
from elasticsearch import AsyncElasticsearch, MeteorjsonSerializer

es = AsyncElasticsearch(
    ...,
    serializer=MeteorjsonSerializer()
)
```
:::

::::


## Nodes [nodes]


### Node implementations [_node_implementations]

The default node class for synchronous I/O is `urllib3` and the default node class for asynchronous I/O is `aiohttp`.

For all of the built-in HTTP node implementations like `urllib3`, `requests`, and `aiohttp` you can specify with a simple string to the `node_class` parameter:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
from elasticsearch import Elasticsearch

client = Elasticsearch(
    ...,
    node_class="requests"
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
from elasticsearch import AsyncElasticsearch

client = AsyncElasticsearch(
    ...,
    node_class="httpxasync"
)
```
:::

::::

You can also specify a custom node implementation via the `node_class` parameter:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
from elasticsearch import Elasticsearch
from elastic_transport import Urllib3HttpNode

class CustomHttpNode(Urllib3HttpNode):
    ...

client = Elasticsearch(
    ...
    node_class=CustomHttpNode
)
```
:::

:::{tab-item} Async Python
:sync: async
```python
from elasticsearch import AsyncElasticsearch
from elastic_transport import AophttpHttpNode

class CustomHttpNode(AiohttpHttpNode):
    ...

client = AsyncElasticsearch(
    ...
    node_class=CustomHttpNode
)
```
:::

::::

### HTTP connections per node [_http_connections_per_node]

Each node contains its own pool of HTTP connections to allow for concurrent requests. This value is configurable via the `connections_per_node` parameter:

::::{tab-set}
:group: sync_or_async

:::{tab-item} Standard Python
:sync: sync
```python
client = Elasticsearch(
    ...,
    connections_per_node=5
)
```
:::

::::{tab-item} Async Python
:sync: async
```python
client = AsyncElasticsearch(
    ...,
    connections_per_node=5
)
```
:::

:::
