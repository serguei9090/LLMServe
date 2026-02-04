import glob
import os
from llm_config import discover_llm_client, MODEL_PATH

# Setup the client (Auto-discovery)
client = discover_llm_client()

def analyze_log_batch(log_lines):
    prompt = f"""
    Analyze the following system logs. Identify the root cause and suggest a DevOps fix.
    Logs:
    {log_lines}
    """
    
    response = client.chat.completions.create(
        model=MODEL_PATH,
        messages=[{"role": "system", "content": "You are a Senior SRE/AIOps assistant."},
                  {"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def process_log_directory(log_dir):
    """
    Scans a directory for .log files, reads for errors, and analyzes them.
    """
    log_files = glob.glob(os.path.join(log_dir, "*.log"))
    
    if not log_files:
        print(f"No .log files found in {log_dir}")
        return

    all_errors = []

    print(f"Scanning {len(log_files)} log files in '{log_dir}'...")

    for log_file in log_files:
        print(f" -> Reading {log_file}...")
        try:
            with open(log_file, "r", encoding="utf-8") as f:
                for line in f:
                    # Simple case-insensitive filter for "error"
                    if "error" in line.lower():
                        all_errors.append(f"[{os.path.basename(log_file)}] {line.strip()}")
        except Exception as e:
            print(f"    [WARN] Could not read {log_file}: {e}")

    if all_errors:
        print(f"\nFound {len(all_errors)} error lines. Analyzing...")
        
        # Analyze in chunks if too many lines (e.g., 20 lines per batch)
        chunk_size = 20
        for i in range(0, len(all_errors), chunk_size):
            batch = all_errors[i:i + chunk_size]
            print(f"\n--- Analysis Report (Batch {i//chunk_size + 1}) ---")
            report = analyze_log_batch("\n".join(batch))
            print(report)
            print("-" * 50)
    else:
        print("No errors found in the logs.")

if __name__ == "__main__":
    # Point this to your local logs directory
    process_log_directory("logs")