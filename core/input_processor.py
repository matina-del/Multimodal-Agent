import base64
from io import BytesIO
from typing import Optional, Union
from PIL import Image
import speech_recognition as sr
from pydub import AudioSegment

class MultiModalInputProcessor:
    """多模态输入处理器"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
    
    def process_image(self, image_source: Union[str, bytes]) -> str:
        """处理图像输入，返回base64编码"""
        if isinstance(image_source, str):
            if image_source.startswith("http"):
                import requests
                response = requests.get(image_source)
                image = Image.open(BytesIO(response.content))
            else:
                image = Image.open(image_source)
        else:
            image = Image.open(BytesIO(image_source))
        
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode()
    
    def process_audio(self, audio_source: Union[str, bytes]) -> str:
        """处理音频输入，返回文字转录"""
        if isinstance(audio_source, str):
            with sr.AudioFile(audio_source) as source:
                audio_data = self.recognizer.record(source)
        else:
            audio_data = sr.AudioData(audio_source, 16000, 2)
        
        import whisper
        model = whisper.load_model("base")
        result = model.transcribe(audio_source if isinstance(audio_source, str) else audio_source)
        return result["text"]
    
    def process_video(self, video_path: str) -> dict:
        """处理视频输入"""
        import cv2
        cap = cv2.VideoCapture(video_path)
        frames = []
        fps = cap.get(cv2.CAP_PROP_FPS)
        
        frame_count = 0
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            if frame_count % int(fps) == 0:
                frames.append(frame)
            frame_count += 1
        cap.release()
        
        return {
            "frame_count": len(frames),
            "fps": fps,
            "frames": frames[:30]
        }