# AI 抖音直播 Demo 集合

这是一系列独立的demo，让你快速看到每个模块的效果。

## 📁 Demo列表

1. **01_ai_topic_generator.py** - AI生成直播话题
2. **02_tts_voice.py** - 文字转语音（生成真人语音）
3. **03_simple_avatar.py** - 简单的虚拟形象动画
4. **04_lipsync_demo.py** - 嘴型同步演示

## 🚀 快速开始

### 1. 安装依赖

```bash
# 进入demo目录
cd ai-live-streaming-demos

# 安装Python依赖
pip3 install edge-tts openai pillow opencv-python numpy matplotlib

# 如果要用Claude API，设置环境变量
export ANTHROPIC_API_KEY="你的API密钥"

# 如果要用OpenAI
export OPENAI_API_KEY="你的API密钥"
```

### 2. 运行各个Demo

```bash
# Demo 1: AI生成话题
python3 01_ai_topic_generator.py

# Demo 2: 语音合成
python3 02_tts_voice.py

# Demo 3: 简单虚拟形象
python3 03_simple_avatar.py

# Demo 4: 嘴型同步
python3 04_lipsync_demo.py
```

## 💰 成本说明

- **Demo 1**: 使用免费API额度或本地方案
- **Demo 2**: 完全免费（Edge-TTS）
- **Demo 3-4**: 完全免费（本地生成）

## 📝 注意事项

- 这些是**独立demo**，只为演示效果
- Mac M1 可以直接运行
- 每个demo都有详细注释
- 生成的文件会保存在 `output/` 目录

## 🎯 下一步

看完demo效果后，可以：
1. 使用 VRoid Studio 创建专业3D模型
2. 使用 VTube Studio 驱动模型
3. 整合所有模块做完整直播系统
