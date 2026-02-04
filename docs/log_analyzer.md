# Log Analyzer Tool (logread.py)

The Log Analyzer is an AIOps experiment designed to automate the process of debugging system logs using the local LLM.

## How it Works

1. **Log Tailing**: Uses `tail -F` via a subprocess to monitor a specified log file in real-time.
2. **Error Filtering**: Monitors for lines containing "ERROR" or "CRITICAL".
3. **Batching**: Collects clusters of errors (default: 5 lines) before triggering analysis.
4. **LLM Reasoning**: Sends the error cluster to the local LLM with a system prompt casting the model as a "Senior SRE/AIOps assistant".
5. **Insight Generation**: The LLM identifies the root cause and suggests DevOps fixes.

## Configuration

In `logread.py`:
- `client = openai.OpenAI(...)`: Configures the connection to the local server.
- `batch_size`: Hardcoded to 5 lines.
- `model`: Defaults to `meta-llama/Llama-3.1-8B-Instruct`.

## Potential Use Cases
- Automated alerting triage.
- Pre-filtering logs for human SRE review.
- Identifying recurring patterns in "flaky" distributed systems.
