import asyncio
import os
from core.multimodal_agent import MultiModalAgent

# 你的配置
os.environ["OPENAI_API_KEY"] = "sk-在这里填真是密钥"
os.environ["OPENAI_BASE_URL"] = "https://api.gptsapi.net/v1"

async def main():
    print("🤖 多模态引擎已唤醒！(输入 '退出' 结束对话)")
    print("💡 提示：你可以打字聊天，也可以直接粘贴图片/音频的电脑本地路径（如 C:\\xxx.jpg）\n")
    
    config = {"openai_api_key": os.environ["OPENAI_API_KEY"]}
    agent = MultiModalAgent(config)
    
    while True:
        user_input = input("👤 你：").strip()
        # Windows终端右键粘贴路径时，有时候会带双引号，这里把它去掉
        user_input = user_input.strip('"').strip("'")
        
        if user_input == '退出':
            print("👋 对话结束！")
            break
            
        if not user_input:
            continue
            
        message = {}
        # 神奇的逻辑在这里：判断你输入的是不是你电脑里的文件路径
        if os.path.exists(user_input):
            ext = user_input.lower().split('.')[-1]
            if ext in ['jpg', 'jpeg', 'png', 'gif', 'webp']:
                print("📸 检测到图片文件，正在开启视觉引擎分析...")
                message = {"image": user_input, "prompt": "请详细描述这张图片的内容。"}
            elif ext in ['wav', 'mp3', 'm4a', 'flac']:
                print("🎵 检测到音频文件，正在开启语音识别...")
                message = {"audio": user_input}
            elif ext in ['mp4', 'avi', 'mov']:
                print("🎬 检测到视频文件，正在提取关键帧...")
                message = {"video": user_input, "query": "请描述这段视频的内容。"}
            else:
                message = {"text": user_input}
        else:
            # 如果不是路径，那就当做普通文字聊天
            message = {"text": user_input}
        
        try:
            # 调用 Agent 回答
            response = await agent.chat(message, mode="text")
            print(f"🤖 Agent：{response['output']['text']}\n")
        except Exception as e:
            print(f"❌ 运行出错：{e}\n")

if __name__ == "__main__":
    asyncio.run(main())