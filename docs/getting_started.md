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

Create a `.env` file in the root directory. You can copy the example content below:

```env
HF_TOKEN=your_token_here
HUGGING_FACE_HUB_TOKEN=your_token_here

# Active Model Selection
# Recommended for 12GB VRAM: Qwen/Qwen2.5-3B-Instruct
MODEL_PATH=Qwen/Qwen2.5-3B-Instruct
```

## 3. Starting the LLM Server

Choose your preferred backend. Both will serve the model specified in `MODEL_PATH`.

### Option A: vLLM (Standard)
```bash
docker-compose -f docker-compose.vllm.yml up -d
```
*Port: 8000*

### Option B: SGLang (Fast / Structured)
```bash
docker-compose -f docker-compose.sglang.yml up -d
```
*Port: 21000 (Host) -> 30000 (Container)*

*Note: The first run will download the model weights (~15GB for 7B, ~6GB for 3B).*

## 4. Running the Clients

### Basic Chat Test
```bash
python pclient.py
```

### Log Analyzer (AIOps)
To scan the `logs/` directory for errors and analyze them with the local LLM:
1. Ensure your logs are in the `logs/` folder.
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
