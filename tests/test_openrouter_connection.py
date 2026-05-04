import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. Load the keys from your .env file
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

# 2. Setup the OpenRouter client
client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=api_key,
)

# 3. Ask a simple question to verify it works
print("Connecting to OpenRouter...")

try:
    completion = client.chat.completions.create(
      model="openrouter/free",
      messages=[
        {"role": "user", "content": "Say 'Connection Successful' and nothing else."}
      ]
    )
    print(f"Result: {completion.choices[0].message.content}")
except Exception as e:
    print(f"Oops! Something went wrong: {e}")