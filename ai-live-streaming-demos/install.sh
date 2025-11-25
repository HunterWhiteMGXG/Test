#!/bin/bash
# 安装所有依赖的脚本

echo "=========================================="
echo "🚀 安装 AI 直播 Demo 依赖"
echo "=========================================="
echo ""

# 检查Python版本
echo "📋 检查 Python 版本..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ 未找到 Python3，请先安装 Python"
    exit 1
fi

echo ""
echo "📦 安装 Python 依赖..."
echo ""

# 基础依赖
pip3 install --upgrade pip

# AI相关
echo "   安装 AI SDK..."
pip3 install openai anthropic

# TTS语音合成
echo "   安装 TTS 库..."
pip3 install edge-tts

# 图像处理
echo "   安装图像处理库..."
pip3 install pillow numpy

# 视频处理（可选）
echo "   安装视频处理库..."
pip3 install opencv-python

# 音频处理
echo "   安装音频处理库..."
pip3 install wave

echo ""
echo "✅ Python 依赖安装完成！"
echo ""

# 检查ffmpeg
echo "📋 检查 ffmpeg..."
if command -v ffmpeg &> /dev/null; then
    echo "✅ ffmpeg 已安装"
    ffmpeg -version | head -n 1
else
    echo "⚠️  未找到 ffmpeg"
    echo "   ffmpeg 用于音视频转换（可选）"
    echo "   安装命令: brew install ffmpeg"
fi

echo ""
echo "=========================================="
echo "✅ 安装完成！"
echo "=========================================="
echo ""
echo "📝 下一步："
echo "   1. (可选) 设置 API 密钥："
echo "      export OPENAI_API_KEY='your-key'"
echo "      export ANTHROPIC_API_KEY='your-key'"
echo ""
echo "   2. 运行 demo："
echo "      python3 01_ai_topic_generator.py"
echo "      python3 02_tts_voice.py"
echo "      python3 03_simple_avatar.py"
echo "      python3 04_lipsync_demo.py"
echo ""
echo "=========================================="
