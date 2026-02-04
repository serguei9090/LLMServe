import time
from llm_config import discover_llm_client, MODEL_PATH

# Setup the client (Auto-discovery)
client = discover_llm_client()

def query_local_llm(prompt):
    start_time = time.time()
    
    stream = client.chat.completions.create(
        model=MODEL_PATH, # Loaded from .env via llm_config
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )

    print("Response: ", end="", flush=True)
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    
    end_time = time.time()
    print(f"\n\n--- Done in {end_time - start_time:.2f} seconds ---")

# Test it
query_local_llm("Explain how XLA operator fusion helps my RTX 3060.")