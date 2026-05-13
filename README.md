多模态Agent实现跨模态智能交互，能够同时理解和生成文本、图像、语音、视频等多种形式的内容，为用户提供自然流畅的多媒体交互体验。
# Multimodal AI Agent (GPT-4o 驱动)

这是一个基于 GPT-4o 构建的工业级多模态智能体，支持文本、图像、语音、视频四种模态的综合理解与生成。

## 🌟 核心功能
- **多模态理解**：通过 GPT-4o 实现图片深度解析、图表数据提取及视频关键帧分析。
- **语音处理**：集成 Whisper 实现高精度语音转文字，并支持 TTS 语音合成。
- **视觉生成**：通过 DALL-E 3 实现从文本到高质量图像的跨模态生成。
- **鲁棒架构**：具备完善的降级策略，当视觉或语音模块失效时自动切换至纯文本模式。

## 🛠️ 技术栈
- **核心框架**: LangChain, OpenAI API
- **多媒体处理**: OpenCV, Pillow, PyDub, SpeechRecognition
- **部署方案**: Docker (支持 GPU 加速)

## 🚀 快速启动
1. 配置环境变量：`OPENAI_API_KEY`
2. 安装依赖：`pip install -r requirements.txt`
3. 运行：`python main.py`
