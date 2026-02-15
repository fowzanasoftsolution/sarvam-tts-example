
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("SARVAM_API_KEY"),
    base_url="https://api.sarvam.ai/v1"
)

def test_chat(messages, description):
    print(f"\n--- Testing: {description} ---")
    try:
        response = client.chat.completions.create(
            model="sarvam-m",
            messages=messages,
            stream=False
        )
        print("Success:", response.choices[0].message.content)
    except Exception as e:
        print(f"Failed: {e}")

# Scenario 5: User + Assistant (Trailing Assistant)
# Most LLMs expect User as last message for completion.
test_chat([
    {"role": "user", "content": "Hi there."},
    {"role": "assistant", "content": "Hello! How can I help?"}
], "User + Assistant (Trailing Assistant)")
