# 🚀 快速开始指南

## 1️⃣ 安装依赖（5分钟）

### 方法一：自动安装（推荐）
```bash
cd ai-live-streaming-demos
chmod +x install.sh
./install.sh
```

### 方法二：手动安装
```bash
# 安装 Python 依赖
pip3 install edge-tts openai anthropic pillow opencv-python numpy

# 安装 ffmpeg（可选，用于音视频转换）
brew install ffmpeg
```

## 2️⃣ 运行 Demo

### Demo 1: AI生成话题 ✨
```bash
python3 01_ai_topic_generator.py
```

**效果预览：**
- 自动生成3个直播话题
- 包含标题、开场白、讨论点
- 支持多种主题（美食、科技、娱乐等）

**无需API密钥**：会使用本地模板生成

---

### Demo 2: 语音合成 🎙️
```bash
python3 02_tts_voice.py
```

**效果预览：**
- 将文字转换成真人般的语音
- 多种声音可选（男声、女声）
- 生成 MP3 音频文件

**完全免费**：使用 Edge-TTS

---

### Demo 3: 虚拟形象 🎭
```bash
python3 03_simple_avatar.py
```

**效果预览：**
- 生成2D虚拟形象
- 展示多种表情（开心、惊讶、说话等）
- 可生成动画视频

**完全免费**：本地生成

---

### Demo 4: 嘴型同步 💋
```bash
python3 04_lipsync_demo.py
```

**效果预览：**
- 根据语音自动生成嘴型动画
- 音频和画面完美同步
- 生成完整视频

**完全免费**：本地生成

---

## 3️⃣ 查看生成的文件

所有生成的文件都在 `output/` 目录：

```
output/
├── topics_*.json          # AI生成的话题
├── voice_*.mp3            # 语音文件
├── avatar_expressions.png # 表情对比图
├── avatar_animation.mp4   # 虚拟形象动画
└── lipsync_video.mp4      # 嘴型同步视频
```

## 4️⃣ 使用 API 增强效果（可选）

如果你有 API 密钥，可以获得更好的效果：

### OpenAI API
```bash
export OPENAI_API_KEY="sk-..."
python3 01_ai_topic_generator.py
```

### Claude API
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
python3 01_ai_topic_generator.py
```

## 5️⃣ 下一步：搭建完整直播系统

### Mac M1 推荐方案：

1. **3D模型**：
   - 下载 [VRoid Studio](https://vroid.com/studio)
   - 10-30分钟创建一个3D角色
   - 导出为 `.vrm` 文件

2. **驱动模型**：
   - 下载 [VTube Studio](https://denchisoft.com/)
   - 导入 VRoid 模型
   - 配置麦克风，实现嘴型同步

3. **直播推流**：
   - 下载 [OBS Studio](https://obsproject.com/)
   - 添加 VTube Studio 窗口捕获
   - 设置抖音推流地址

4. **AI自动化**：
   - 使用这些 demo 的代码
   - 整合 AI 生成话题 + TTS 语音
   - 通过虚拟音频设备输入到 VTube Studio

## 🎯 完整架构示意

```
┌─────────────┐
│ AI生成话题  │ (Demo 1)
└──────┬──────┘
       ↓
┌─────────────┐
│ TTS语音合成 │ (Demo 2)
└──────┬──────┘
       ↓
┌─────────────────┐
│ VTube Studio    │ (真实项目用这个，不是Demo 3/4)
│ + VRoid 3D模型  │
└──────┬──────────┘
       ↓
┌─────────────┐
│ OBS 推流    │
└──────┬──────┘
       ↓
┌─────────────┐
│ 抖音直播    │
└─────────────┘
```

## 💰 成本估算

### 纯免费方案
- ✅ Demo 1-4：完全免费
- ✅ VRoid Studio：免费
- ✅ VTube Studio：免费版（有水印）
- ✅ OBS：免费
- **总成本：0元**

### 优化方案
- VTube Studio Pro：$15.99（去水印）
- AI API：按需付费（~$0.01/次）
- **总成本：$16 一次性 + 月运行成本 $5-20**

## ❓ 常见问题

### Q: Demo能直接用于直播吗？
A: Demo仅用于演示效果。真实直播建议用 VTube Studio + VRoid。

### Q: Mac M1 能跑吗？
A: 完全支持！所有 demo 和推荐软件都原生支持 Mac M1。

### Q: 不会编程能用吗？
A: VRoid Studio 和 VTube Studio 都是图形化软件，无需编程。

### Q: 效果能以假乱真吗？
A: 语音已经接近真人，3D形象需要精心调整。建议先做 MVP 测试效果。

## 📞 获取帮助

- 查看详细文档：`README.md`
- 检查代码注释：每个文件都有详细说明
- 查看输出文件：运行后检查 `output/` 目录

---

**祝你直播成功！** 🎉
