# Simple config dictionary. You can also use YAML/JSON.
CONFIG = {
    "camera": {
        "src": 0,
        "width": 1280,
        "height": 720
    },
    "models": {
        "yolo": {"path": "models/yolo/yolov8n.pt", "use_coral": False, "confidence_threshold": 0.7},
        "ocr": {"engine": "tesseract"},
        "vlm": {"type": "blip2"},
        "llm": {"path": None, "type": "enhanced_vlm"},
        "asr": {"path": "models/asr/vosk-model-small", "listen_duration": 3},
        "tts": {"voice": "alloy"}
    },
    "loop_delay":0.2
}