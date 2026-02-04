# Dependency Map

This document outlines the dependencies between internal modules and external libraries.

## Internal Module Dependencies

| Module | Purpose | Depends On |
|--------|---------|------------|
| `pclient.py` | Basic LLM Client | `openai` |
| `logread.py` | AIOps Log Analyzer | `openai`, `subprocess`, `json` |
| `docker-compose.vllm.yml` | vLLM Infrastructure | `vllm/vllm-openai` Docker Image |
| `docker-compose.sglang.yml` | SGLang Infrastructure | `lmsysorg/sglang` Docker Image |

## External Dependencies

### Python Libraries (Managed by `uv`)
- **openai**: used for communication with the inference servers.
- **subprocess**: (Standard Library) used in `logread.py` to tail system logs.

### Infrastructure
- **NVIDIA Container Toolkit**: Required for GPU pass-through to Docker containers.
- **Docker & Docker Compose**: Orchestrates the serving environment.
- **Hugging Face Hub**: Source for model weights (requires `HF_TOKEN`).

## Infrastructure Mapping
```mermaid
graph TD
    A[Python Client] -->|HTTP/REST| B{Local API Gateway}
    B -->|Port 8000| C[vLLM Container]
    B -->|Port 30000| D[SGLang Container]
    C --> E[GPU 0]
    D --> E[GPU 0]
    C -.-> F[HuggingFace Cache]
    D -.-> F[HuggingFace Cache]
```
