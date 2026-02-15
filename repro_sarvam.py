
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

# Scenario 1: System + User
test_chat([
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello."}
], "System + User")

# Scenario 2: Just User
test_chat([
    {"role": "user", "content": "Hello."}
], "Just User")

# Scenario 3: User + User (Unlikely to work, but testing)
test_chat([
    {"role": "user", "content": "Hi there."},
    {"role": "user", "content": "Hello."}
], "User + User")

# Scenario 4: User + Assistant + User
test_chat([
    {"role": "user", "content": "Hi there."},
    {"role": "assistant", "content": "Hello! How can I help?"},
    {"role": "user", "content": "I need help."}
], "User + Assistant + User")
