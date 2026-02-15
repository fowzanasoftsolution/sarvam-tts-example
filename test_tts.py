import asyncio
import os
from dotenv import load_dotenv
from livekit.plugins import sarvam
from livekit.agents import tts

load_dotenv()

import aiohttp

async def test_tts():
    api_key = os.environ.get("SARVAM_API_KEY")
    if not api_key:
        print("SARVAM_API_KEY not found.")
        return

    async with aiohttp.ClientSession() as session:
        print("Testing Sarvam TTS (bulbul:v3)...")
        try:
            tts_instance = sarvam.TTS(
                target_language_code="en-IN",
                model="bulbul:v3",
                speaker="priya",
                api_key=api_key,
                http_session=session  # Pass session explicitly
            )
            
            text = "Hello, this is a test of the Sarvam text to speech system."
            print(f"Synthesizing: '{text}'")
            
            text = "Hello, this is a test of the Sarvam text to speech system."
            print(f"Synthesizing (Streaming): '{text}'")
            
            # Use stream() to test WebSocket connection
            stream = tts_instance.stream()
            
            # Generate audio
            # We need to feed text to the stream
            async def feed_text():
                stream.push_text(text)
                stream.flush()
                # stream.end_input() # Usually called when done
                
                # For test, we can just push and flush
                # But we need to ensure the stream stays open long enough
                # livekit agents usually close it? 
                # Actually, stream.close() is called by the agent framework when done.
                # Let's just push text and see if we get audio.
                
                # We need to signal end of input to the stream so it knows we are done sending text
                stream.end_input() 

            # Start feeding text in parallel
            asyncio.create_task(feed_text())
            
            count = 0
            async for audio_chunk in stream:
                count += 1
                # Audio chunk is SynthesizedAudio
                if hasattr(audio_chunk.frame, 'to_ndarray'):
                     # Just checks if it has a frame
                     print(f"Received audio frame {count}: {audio_chunk.frame.samples} samples")

            print(f"Total chunks: {count}")
            await stream.aclose()
            print("TTS Streaming Test Complete.")
            print("TTS Test Complete.")
            
        except Exception as e:
            print(f"Error testing bulbul:v3: {e}")
            import traceback
            traceback.print_exc()

        print("\nTesting Sarvam TTS (bulbul:v2)...")
        try:
            tts_instance = sarvam.TTS(
                target_language_code="en-IN",
                model="bulbul:v2",
                speaker="anushka",
                api_key=api_key,
                http_session=session
            )
            
            text = "Hello, this is a test of version 2."
            print(f"Synthesizing: '{text}'")
            
            chunked_stream = tts_instance.synthesize(text)
            
            count = 0
            async for audio_chunk in chunked_stream:
                count += 1
                print(f"Received audio chunk {count}: {len(audio_chunk.frame.data)} bytes")
                
            print(f"Total chunks: {count}")
            print("TTS v2 Test Complete.")

        except Exception as e:
             print(f"Error testing bulbul:v2: {e}")


if __name__ == "__main__":
    asyncio.run(test_tts())
