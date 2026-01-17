## Gemma Embedding Service

### About
An offline, CPU-optimized embedding API powered by `google/embeddinggemma-300m`. The model is **baked into the Docker image**, ensuring zero runtime downloads and instant startup. It features a built-in, configurable LRU cache.

### Docker Pull & Run (Easiest)
If you don't have a Hugging Face token or want to skip the build process, you can use the pre-built image from [Docker Hub](https://hub.docker.com/r/gofar533/gemma-embed):
```bash
docker run -p 8000:8000 gofar533/gemma-embed:v1
```

### Docker Build & Run
**Build (Requires Hugging Face Token)**
```bash
docker build --build-arg HF_TOKEN=your_hf_token -t gemma-embed:latest .
```

**Run Local Build**
```bash
docker run -p 8000:8000 \
  -e ENABLE_CACHE=true \
  -e CACHE_MAX_SIZE=10000 \
  gemma-embed:latest
```

### Usage
**Endpoint:** `POST /embed`

**Body:**
```json
{
  "inputs": ["your text here"],
  "use_cache": true
}
```

### Cleanup
1. Stop and remove container: `docker ps -aq --filter ancestor=gemma-embed | xargs -r docker rm -f`
2. Remove image: `docker rmi gemma-embed`