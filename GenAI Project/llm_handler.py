import os
import requests
from dotenv import load_dotenv

# Load .env file
load_dotenv(dotenv_path=".env")

# Get API key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    print("ERROR: OPENROUTER_API_KEY not found")

else:
    OPENROUTER_API_KEY = OPENROUTER_API_KEY.strip()


def generate_content(prompt):
    """
    Generate content using OpenRouter API
    """

    if not OPENROUTER_API_KEY:
        return "ERROR: API key not loaded"

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "GenAI Project"
    }

    data = {
        "model": "openai/gpt-4o",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 500
    }

    try:
        response = requests.post(url, headers=headers, json=data)

        if response.status_code != 200:
            return f"API error {response.status_code}: {response.text}"

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return f"Error: {e}"