from openai import OpenAI
from typing import Optional
from PIL import Image
from io import BytesIO

class MultiModalOutputGenerator:
    """多模态输出生成器"""
    
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
    
    def generate_image(self, prompt: str, size: str = "1024x1024") -> Image:
        """生成图像"""
        response = self.client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size=size,
            quality="standard",
            n=1
        )
        image_url = response.data[0].url
        import requests
        img_response = requests.get(image_url)
        return Image.open(BytesIO(img_response.content))
    
    def text_to_speech(self, text: str, voice: str = "alloy", speed: float = 1.0) -> bytes:
        """文本转语音"""
        response = self.client.audio.speech.create(
            model="tts-1",
            voice=voice,
            input=text,
            speed=speed
        )
        return response.content
    
    def generate_response(self, user_input: str, context: Optional[dict] = None, include_image: bool = False, include_voice: bool = False) -> dict:
        """生成综合响应"""
        system_prompt = "你是一个友好的多模态AI助手，可以处理文本、图像、语音等多种输入。"
        if context:
            system_prompt += f"\n\n上下文信息：{context}"
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
        
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            max_tokens=1500
        )
        text_response = response.choices[0].message.content
        result = {"text": text_response}
        
        if include_image:
            result["image"] = self.generate_image(text_response[:500])
        if include_voice:
            result["audio"] = self.text_to_speech(text_response)
        return result