# Getting Started

Follow these steps to set up and run LLMServe.

## Prerequisites
- **OS**: Linux or Windows (WSL2 recommended for Docker).
- **GPU**: NVIDIA GPU with at least 12GB VRAM (recommended for Llama 3.1 8B AWQ).
- **Tools**:
  - [Docker](https://docs.docker.com/get-docker/) with NVIDIA Container Toolkit.
  - [uv](https://github.com/astral-sh/uv) (Python package manager).

## 1. Project Setup

Clone the repository and install Python dependencies:

```bash
uv sync
```

## 2. Environment Configuration

Create a `.env` file in the root directory and add your Hugging Face token:

```env
HF_TOKEN=your_token_here
```

## 3. Starting the LLM Server

Choose your preferred backend.

### Option A: vLLM (Standard)
```bash
docker-compose -f docker-compose.vllm.yml up -d
```

### Option B: SGLang (Fast / Structured)
```bash
docker-compose -f docker-compose.sglang.yml up -d
```

*Note: The first run will download the model weights (~5-8GB).*

## 4. Running the Clients

### Basic Chat Test
```bash
python pclient.py
```

### Log Analyzer (AIOps)
To monitor errors in a log file (e.g., `app.log`):
1. Uncomment the `tail_and_analyze` line in `logread.py`.
2. Run:
```bash
python logread.py
```

## 5. Cleaning Up
To stop the servers and release GPU memory:
```bash
docker-compose -f docker-compose.vllm.yml down
# OR
docker-compose -f docker-compose.sglang.yml down
```
