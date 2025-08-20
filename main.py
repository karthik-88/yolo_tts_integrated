#!/usr/bin/env python3
"""
Main entrypoint: capture -> detect -> describe -> speak -> listen (follow-up)
Simple loop with button/wake-word gating recommended to save CPU.
"""
import time
from vision.image_capture import Camera
from vision.detector import Detector
from vision.ocr import OCR
from language.vlm import describe_scene
from language.llm_inference import LLMWrapper
from speech.asr import ASR
from speech.tts import TTS
from utils.config_loader import cfg

def main():
    cam = Camera(cfg()["camera"])
    detector = Detector(cfg()["models"]["yolo"])
    ocr = OCR(cfg()["models"]["ocr"])
    llm = LLMWrapper(cfg()["models"]["llm"])
    asr = ASR(cfg()["models"]["asr"])
    tts = TTS(cfg()["models"]["tts"])

    try:
        while True:
            frame = cam.read_frame()
            objects = detector.detect(frame)
            text_regions = ocr.extract_text(frame)
            description = describe_scene(frame, objects, text_regions)
            tts.speak(description)

            # Listen for voice commands (non-blocking)
            query = asr.listen_short(timeout=4.0)  # seconds
            if query:
                print(f"Voice command: {query}")
                # Use enhanced VLM to handle voice commands
                answer = describe_scene(frame, objects, text_regions, voice_command=query)
                tts.speak(answer)

            time.sleep(cfg().get("loop_delay", 0.5))
    except KeyboardInterrupt:
        print("Exiting...")
    finally:
        cam.close()

if __name__ == "__main__":
    main()