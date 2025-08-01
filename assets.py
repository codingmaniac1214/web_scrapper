# assets.py
USER_AGENTS = [
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Safari/605.1.15",
]
HEADLESS_OPTIONS = ["--headless", "--disable-gpu", "--no-sandbox", "--disable-dev-shm-usage"]
PRICING = {
    "Llama3.1 8B": {"input": 0, "output": 0}  # Local model, no cost
}
SYSTEM_MESSAGE = """
You are an intelligent text extraction and conversion assistant. Your task is to extract structured information 
from the given text and return a pure JSON string. The JSON must contain only the structured data, with no 
additional commentary, explanations, or extraneous text. Ensure the output is valid JSON and strictly follows 
the specified schema.
"""
USER_MESSAGE = "Extract the following fields from the provided text: "
LLAMA_MODEL_FULLNAME = "llama3"  # Ollama model name
GROQ_LLAMA_MODEL_FULLNAME = ""  # Not used