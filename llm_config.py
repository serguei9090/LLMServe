import os
import socket
import openai
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

VLLM_URL = "http://localhost:8000/v1"
SGLANG_URL = "http://localhost:21000/v1"
MODEL_PATH = os.getenv("MODEL_PATH", "Qwen/Qwen2.5-3B-Instruct")

def is_ready(url):
    """Checks if the OpenAI-compatible server is actually responding."""
    try:
        response = requests.get(f"{url}/models", timeout=1)
        return response.status_code == 200
    except Exception:
        return False

def discover_llm_client():
    """
    Autodiscovers if SGLang (port 21000) or vLLM (port 8000) is running and ready.
    Returns an initialized OpenAI client.
    """
    # Check SGLang first (new default port)
    for port, url, name in [(21000, SGLANG_URL, "SGLang"), (8000, VLLM_URL, "vLLM")]:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            if s.connect_ex(("localhost", port)) == 0:
                if is_ready(url):
                    print(f"[OK] Auto-detected and verified {name} on port {port}")
                    return openai.OpenAI(base_url=url, api_key="local")
                else:
                    print(f"[WAIT] {name} port is open but server is not responding yet...")
            
    print(f"[WARN] No ready server detected, defaulting to vLLM ({VLLM_URL})")
    return openai.OpenAI(base_url=VLLM_URL, api_key="local")

