import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("SARVAM_API_KEY"),
    base_url="https://api.sarvam.ai/v1"
)

print("Testing Sarvam-M with OpenAI Client...")
try:
    print("Sending request (stream=True)...")
    stream = client.chat.completions.create(
        model="sarvam-m",
        messages=[{"role": "user", "content": "Hello, how are you?"}],
        stream=True
    )
    print("Stream created. Iterating chunks...")
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n\nStreaming verification complete.")
except Exception as e:
    print(f"\nError during streaming: {e}")

    print("\nRetrying with stream=False...")
    try:
        response = client.chat.completions.create(
            model="sarvam-m",
            messages=[{"role": "user", "content": "Hello, how are you?"}],
            stream=False
        )
        print("Response:", response.choices[0].message.content)
    except Exception as e2:
        print(f"Error during non-streaming: {e2}")
