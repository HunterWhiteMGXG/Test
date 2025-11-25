# AI 抖音直播 Demo 集合

这是一系列独立的demo，让你快速看到每个模块的效果。

## 📁 Demo列表

### 在线版本（需要网络）
1. **01_ai_topic_generator.py** - AI生成直播话题（可选API或本地模板）
2. **02_tts_voice.py** - 文字转语音（Edge-TTS，需联网但免费）
3. **03_simple_avatar.py** - 简单的虚拟形象动画（完全本地）
4. **04_lipsync_demo.py** - 嘴型同步演示（完全本地）
5. **05_integrated_demo.py** - 完整流程演示

### 离线版本（完全不需要网络）✨
1. **01_ai_topic_generator_local.py** - 本地AI生成话题（Ollama或模板）
2. **02_tts_voice_local.py** - macOS自带TTS（完全离线）
3. **03-05** - 同上（本来就是离线的）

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

### 在线版本
- **Demo 1**: 使用免费API额度或本地模板（免费）
- **Demo 2**: Edge-TTS（需联网但免费）
- **Demo 3-5**: 完全免费（本地生成）

### 离线版本（推荐）
- **完全免费** ✨
- **完全离线** - 不需要网络
- **无需API密钥**

## 🌐 运行方式对比

| 模块 | 在线版 | 离线版 | 推荐 |
|------|--------|--------|------|
| AI话题 | API或模板 | Ollama/模板 | 离线版 |
| 语音合成 | Edge-TTS | macOS TTS | 在线版（音质更好） |
| 虚拟形象 | 本地 | 本地 | 都可以 |

更多部署方案请查看: **[DEPLOYMENT.md](DEPLOYMENT.md)**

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
