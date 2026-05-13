from openai import OpenAI
from typing import Optional
import base64

class MultiModalUnderstanding:
    """多模态理解引擎"""
    
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
    
    def analyze_image(self, image_data: str, prompt: str = "详细描述这张图片的内容") -> str:
        """使用GPT-4o分析图像"""
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{image_data}"}}
                    ]
                }
            ],
            max_tokens=1000
        )
        return response.choices[0].message.content
    
    def extract_chart_data(self, image_data: str) -> dict:
        """从图表图像中提取数据"""
        prompt = """分析这张图表，提取其中的数据和结构信息。
        请返回JSON格式：
        {
            "chart_type": "柱状图/折线图/饼图等",
            "title": "图表标题",
            "x_axis": {"label": "X轴标签", "values": [...]},
            "y_axis": {"label": "Y轴标签", "values": [...]},
            "data_points": [{"label": "标签", "value": 数值}, ...]
        }"""
        
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{image_data}"}}
                    ]
                }
            ],
            max_tokens=2000
        )
        import json
        return json.loads(response.choices[0].message.content)
    
    def video_understanding(self, frames: list, query: str) -> str:
        """理解视频内容"""
        selected_frames = frames[::len(frames)//5][:5]
        content = [{"type": "text", "text": f"视频分析任务：{query}\n\n请分析以下关键帧图片，描述视频内容。"}]
        
        for frame in selected_frames:
            import cv2
            _, buffer = cv2.imencode('.png', frame)  # 修复了这里的语法错误
            frame_base64 = base64.b64encode(buffer).decode()
            content.append({
                "type": "image_url",
                "image_url": {"url": f"data:image/png;base64,{frame_base64}"}
            })
        
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": content}],
            max_tokens=1500
        )
        return response.choices[0].message.content