from openai import OpenAI

# 导入刚才建好的三个核心模块
from core.input_processor import MultiModalInputProcessor
from core.understanding import MultiModalUnderstanding
from core.output_generator import MultiModalOutputGenerator

class MultiModalAgent:
    """多模态Agent主类"""
    
    def __init__(self, config: dict):
        self.input_processor = MultiModalInputProcessor()
        self.understanding = MultiModalUnderstanding(config["openai_api_key"])
        self.output_generator = MultiModalOutputGenerator(config["openai_api_key"])
        self.client = OpenAI(api_key=config["openai_api_key"])
    
    async def process_input(self, input_data: dict) -> dict:
        """处理多种类型的输入"""
        result = {"type": "unknown", "content": None}
        
        if "text" in input_data:
            result = {"type": "text", "content": input_data["text"]}
        
        elif "image" in input_data:
            image_data = self.input_processor.process_image(input_data["image"])
            analysis = self.understanding.analyze_image(
                image_data,
                input_data.get("prompt", "描述这张图片")
            )
            result = {"type": "image", "content": analysis, "image_data": image_data}
        
        elif "audio" in input_data:
            text = self.input_processor.process_audio(input_data["audio"])
            result = {"type": "audio", "transcribed": text}
        
        elif "video" in input_data:
            video_info = self.input_processor.process_video(input_data["video"])
            analysis = self.understanding.video_understanding(
                video_info["frames"],
                input_data.get("query", "描述视频内容")
            )
            result = {"type": "video", "content": analysis, "metadata": video_info}
        
        return result
    
    async def chat(self, message: dict, mode: str = "text") -> dict:
        """对话交互"""
        input_result = await self.process_input(message)
        
        user_message = input_result["content"]
        if input_result["type"] == "image":
            # 把真正的视觉分析结果喂给输出大模型
            user_message = f"图片视觉分析结果为：{input_result['content']}\n请根据以上分析，直接回答用户的提问：{message.get('prompt', '这是什么？')}"
        
        include_image = mode in ["image", "multimodal"]
        include_voice = mode in ["voice", "multimodal"]
        
        response = self.output_generator.generate_response(
            user_input=user_message,
            context=message.get("context"),
            include_image=include_image,
            include_voice=include_voice
        )
        
        return {
            "input_type": input_result["type"],
            "output": response
        }