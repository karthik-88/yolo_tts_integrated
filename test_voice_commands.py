#!/usr/bin/env python3
"""
Test script for voice commands
"""
import time
from speech.asr import ASR
from speech.tts import TTS
from language.vlm import describe_scene
from utils.config_loader import cfg

def test_voice_commands():
    print("🎤 Voice Command Test Started!")
    print("=" * 50)
    print("Available commands:")
    print("- 'What do you see?'")
    print("- 'Count objects'") 
    print("- 'Is there a person?'")
    print("- 'Is there a cell phone?'")
    print("- 'Exit' to quit")
    print("=" * 50)
    
    # Initialize components
    asr = ASR(cfg()["models"]["asr"])
    tts = TTS(cfg()["models"]["tts"])
    
    # Simulate some detected objects for testing
    test_objects = [
        {"label": "person", "score": 0.95, "bbox": [100, 100, 200, 300]},
        {"label": "cell phone", "score": 0.87, "bbox": [150, 150, 180, 200]}
    ]
    
    test_ocr = {"raw_text": "Hello World"}
    
    try:
        while True:
            print("\n🎤 Listening for voice command... (speak now)")
            
            # Listen for voice command
            command = asr.listen_short(timeout=5.0)
            
            if command:
                print(f"🗣️  Heard: '{command}'")
                
                # Handle exit command
                if "exit" in command.lower():
                    tts.speak("Goodbye!")
                    print("👋 Exiting...")
                    break
                
                # Process the command
                response = describe_scene(None, test_objects, test_ocr, voice_command=command)
                print(f"🤖 Response: {response}")
                
                # Speak the response
                tts.speak(response)
                
            else:
                print("🔇 No voice command detected")
                
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n👋 Test interrupted by user")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_voice_commands()
