# Vector Search

Vector search goes beyond traditional keyword matching by using numerical embeddings to measure semantic similarity between pieces of data. This allows it to understand context and meaning, enabling accurate retrieval across text, images, audio, and other modalities, even when keywords or exact phrasing are missing.

## Qdrant

[Qdrant](https://qdrant.tech/) is an open-source vector search engine, a dedicated solution built in Rust for scalable vector search.

Run in Docker:

```bash
docker pull qdrant/qdrant
```

```bash
docker run -p 6333:6333 -p 6334:6334 \
   -v "$(pwd)/qdrant_storage:/qdrant/storage:z" \
   qdrant/qdrant
```

* 6333 – REST API port
* 6334 – gRPC API port

`docker run` command mounts local storage to keep data persistent: [`qdrant_storage`](./qdrant_storage/)

### Qdrant Dashboard

Web UI available at: [http://localhost:6333/dashboard](http://localhost:6333/dashboard)

It allows to study data and semantic similarity vissualy.

### Qdrant client

Installation:

```bash
   pip install -q "qdrant-client[fastembed]>=1.14.2"
```

* `qdrant-client` package - official Python Qdrant client.
* [`fastembed`](https://github.com/qdrant/fastembed) package - an optimized embedding (data vectorization) solution designed specifically for Qdrant.
