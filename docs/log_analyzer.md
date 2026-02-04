# Log Analyzer Tool (logread.py)

The Log Analyzer is an AIOps experiment designed to automate the process of debugging system logs using the local LLM.

## How it Works

## How it Works
1. **Directory Scan**: Scans the `logs/` directory for all `*.log` files.
2. **Error Filtering**: Parses files and extracts lines containing "error" (case-insensitive).
3. **Batching**: Groups common errors into chunks (default: 20 lines) for efficient context window usage.
4. **LLM Reasoning**: Sends the error cluster to the local LLM (configured in `.env`) with a system prompt casting the model as a "Senior SRE/AIOps assistant".
5. **Insight Generation**: The LLM identifies the root cause and suggests DevOps fixes.

## Configuration

In `logread.py`:
- `client = discover_llm_client()`: Auto-discovers SGLang (Port 21000) or vLLM (Port 8000).
- `MODEL_PATH`: Loaded from `.env` to ensure the analyzer matches the deployed model.
- `chunk_size`: Defaults to 20 lines per analysis batch.

## Potential Use Cases
- Automated alerting triage.
- Pre-filtering logs for human SRE review.
- Identifying recurring patterns in "flaky" distributed systems.
