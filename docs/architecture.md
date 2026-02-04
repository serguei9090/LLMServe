# Architecture Overview

The LLMServe project follows a client-server architecture designed for high-performance local inference.

## System Components

### 1. Serving Layer (Backends)
The project supports two primary inference engines, managed via Docker Compose:
- **vLLM**: An open-source library for high-throughput and memory-efficient LLM serving. It uses PagedAttention and is optimized for parallel requests.
- **SGLang**: A structured generation language for LLMs that provides high-speed inference with optimized memory management (specifically the RadixAttention mechanism).

### 2. Client Layer
Python-based clients interact with the serving backends using the OpenAI-compatible API:
- **`pclient.py`**: A lightweight chat client that demonstrates streaming responses from the local server.
- **`logread.py`**: A specialized AIOps tool that leverages the local LLM to perform automated root cause analysis on system logs.

### 3. Deployment Flow
1. **GPU Runtime**: Utilizes NVIDIA Docker runtime for GPU acceleration.
2. **Quantization**: Backends are pre-configured with AWQ (4-bit quantization) to fit larger models (like Llama 3.1 8B) into consumer-grade GPUs (e.g., RTX 3060 with 12GB VRAM).
3. **API Interface**: Both backends expose an OpenAI-compatible REST API, making it easy to swap between them or use standard SDKs.

## Data Flow
`User/Script` -> `OpenAI Python Client` -> `Docker Bridge` -> `vLLM/SGLang (GPU)` -> `Markdown/JSON Response`
