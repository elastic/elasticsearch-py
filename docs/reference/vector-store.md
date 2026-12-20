# Vector store

The `elasticsearch.helpers.vectorstore` module provides higher-level helpers for storing text and vector embeddings in Elasticsearch and running semantic, lexical, or hybrid search over them.

## Quick start

Create a `VectorStore` with a client, an index name, and a retrieval strategy, then add text and search:

```python
from elasticsearch import Elasticsearch
from elasticsearch.helpers.vectorstore import BM25Strategy, VectorStore

client = Elasticsearch("http://localhost:9200")
store = VectorStore(
    client=client,
    index="my-index",
    retrieval_strategy=BM25Strategy(),
)

store.add_texts(["the quick brown fox", "lazy dog"])
hits = store.search(query="quick fox", k=1)
```

By default `add_texts()` creates the index if it does not exist; pass `create_index_if_not_exists=False` to disable that.

## Embedding vectors

Strategies that need embeddings either use a model deployed in Elasticsearch (`model_id`) or an `EmbeddingService` that computes vectors in Python:

```python
from elasticsearch.helpers.vectorstore import DenseVectorStrategy, EmbeddingService

class MyEmbeddingService(EmbeddingService):
    def embed_documents(self, texts):
        return [[0.1, 0.2, 0.3] for _ in texts]

    def embed_query(self, query):
        return [0.1, 0.2, 0.3]

store = VectorStore(
    client=client,
    index="my-vector-index",
    retrieval_strategy=DenseVectorStrategy(),
    embedding_service=MyEmbeddingService(),
)
```

`ElasticsearchEmbeddings` is a ready-made `EmbeddingService` that calls an inference model deployed in Elasticsearch.

If you only pass pre-computed vectors to `add_texts(vectors=...)` and `search(query_vector=...)`, pass `num_dimensions` to the `VectorStore` instead of an embedding service.

## Retrieval strategies

| Strategy | Search |
| --- | --- |
| `BM25Strategy` | Full-text `match` queries. |
| `DenseVectorStrategy(distance=..., model_id=..., hybrid=...)` | `knn` dense-vector search; set `hybrid=True` for a hybrid of kNN and BM25 with RRF. |
| `DenseVectorScriptScoreStrategy(distance=...)` | Exact nearest neighbours with `script_score`. |
| `SparseVectorStrategy(model_id=".elser_model_2")` | Sparse vector retrieval through a deployed sparse model. |

`DistanceMetric` selects the distance (`COSINE`, `DOT_PRODUCT`, `EUCLIDEAN_DISTANCE`, `MAX_INNER_PRODUCT`) where a strategy supports it.

## VectorStore options

`VectorStore` accepts:

- `client`: an `Elasticsearch` client.
- `index`: the name of the index to use.
- `retrieval_strategy`: one of the strategies above.
- `embedding_service`: optional `EmbeddingService` for Python-side embedding.
- `num_dimensions`: vector dimensions, required when vectors are provided without an embedding service.
- `text_field`: the field that stores the text (default `text_field`).
- `vector_field`: the field that stores the embedding vector (default `vector_field`).
- `metadata_mappings`: additional mappings for the `metadata` object.
- `custom_index_settings`: extra index settings applied when the index is created.

Its main methods are `add_texts()`, `search()`, `max_marginal_relevance_search()`, `delete()`, and `close()`.

## Async

`AsyncVectorStore` and the `Async`-prefixed strategies (`AsyncBM25Strategy`, `AsyncDenseVectorStrategy`, ...) expose the same API for asyncio with an `AsyncElasticsearch` client.
