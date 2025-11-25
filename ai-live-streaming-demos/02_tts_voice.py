#!/usr/bin/env python3
"""
Demo 2: 文字转语音（TTS）
展示如何将文字转换成真人般的语音
"""

import os
import asyncio
from datetime import datetime


async def generate_voice_edge_tts(text, voice="zh-CN-XiaoxiaoNeural", output_file=None):
    """
    使用 Edge-TTS 生成语音（免费，效果好）

    常用中文声音：
    - zh-CN-XiaoxiaoNeural: 晓晓（女声，温柔）
    - zh-CN-YunxiNeural: 云希（男声，阳光）
    - zh-CN-YunyangNeural: 云扬（男声，成熟）
    - zh-CN-XiaoyiNeural: 晓伊（女声，活泼）
    """
    try:
        import edge_tts

        if not output_file:
            output_file = f"output/voice_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"

        os.makedirs("output", exist_ok=True)

        print(f"🎙️  正在生成语音...")
        print(f"📝 文本: {text[:50]}...")
        print(f"🗣️  声音: {voice}")

        # 生成语音
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_file)

        print(f"✅ 语音已生成: {output_file}")

        # 获取文件大小
        file_size = os.path.getsize(output_file) / 1024  # KB
        print(f"📦 文件大小: {file_size:.2f} KB")

        return output_file

    except ImportError:
        print("❌ 请先安装: pip3 install edge-tts")
        return None
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        return None


async def list_available_voices():
    """列出所有可用的中文声音"""
    try:
        import edge_tts

        print("🎤 正在获取可用声音列表...\n")

        voices = await edge_tts.list_voices()
        chinese_voices = [v for v in voices if v['Locale'].startswith('zh-')]

        print("=" * 80)
        print("中文声音列表：")
        print("=" * 80)

        for voice in chinese_voices[:10]:  # 只显示前10个
            print(f"\n🎭 {voice['ShortName']}")
            print(f"   性别: {voice['Gender']}")
            print(f"   语言: {voice['Locale']}")
            print(f"   描述: {voice.get('LocalName', 'N/A')}")

        print("\n" + "=" * 80)
        print(f"💡 共有 {len(chinese_voices)} 个中文声音可用")

    except Exception as e:
        print(f"❌ 获取失败: {e}")


async def demo_multiple_voices(text):
    """演示不同声音效果"""

    voices = [
        ("zh-CN-XiaoxiaoNeural", "晓晓-女声温柔"),
        ("zh-CN-YunxiNeural", "云希-男声阳光"),
        ("zh-CN-XiaoyiNeural", "晓伊-女声活泼"),
    ]

    print("\n🎭 生成多个声音版本进行对比...\n")

    for voice_id, voice_name in voices:
        output_file = f"output/voice_{voice_name}_{datetime.now().strftime('%H%M%S')}.mp3"
        print(f"\n--- {voice_name} ---")
        await generate_voice_edge_tts(text, voice_id, output_file)


def play_audio_mac(file_path):
    """在Mac上播放音频"""
    try:
        import subprocess
        print(f"\n🔊 播放音频: {file_path}")
        subprocess.run(["afplay", file_path])
    except Exception as e:
        print(f"⚠️  播放失败: {e}")
        print(f"💡 你可以手动打开文件播放: {file_path}")


async def main():
    print("=" * 80)
    print("🎙️  文字转语音(TTS) Demo")
    print("=" * 80)
    print()

    # 菜单
    print("请选择功能：")
    print("1. 生成语音（使用默认声音）")
    print("2. 生成语音（选择声音）")
    print("3. 对比多个声音")
    print("4. 查看所有可用声音")
    print()

    choice = input("请输入选项 (1-4，直接回车默认1): ").strip()
    if not choice:
        choice = "1"

    if choice == "4":
        # 列出所有声音
        await list_available_voices()
        return

    # 获取要转换的文本
    print("\n请输入要转换的文字（直接回车使用示例文本）:")
    text = input("> ").strip()

    if not text:
        text = """大家好！欢迎来到我的直播间。
        今天要和大家分享一些非常有趣的内容。
        首先，我们来聊聊最近大家都在关注的话题。
        你们有什么想法吗？欢迎在评论区告诉我！"""

    print(f"\n📝 文本内容:\n{text}\n")

    if choice == "1":
        # 使用默认声音
        output_file = await generate_voice_edge_tts(text)
        if output_file:
            # 尝试播放
            play_choice = input("\n🔊 是否播放音频? (y/n，直接回车播放): ").strip().lower()
            if play_choice != 'n':
                play_audio_mac(output_file)

    elif choice == "2":
        # 选择声音
        print("\n可选声音：")
        print("1. 晓晓 (女声，温柔)")
        print("2. 云希 (男声，阳光)")
        print("3. 云扬 (男声，成熟)")
        print("4. 晓伊 (女声，活泼)")

        voice_choice = input("\n请选择声音 (1-4，直接回车默认1): ").strip()

        voice_map = {
            "1": "zh-CN-XiaoxiaoNeural",
            "2": "zh-CN-YunxiNeural",
            "3": "zh-CN-YunyangNeural",
            "4": "zh-CN-XiaoyiNeural"
        }

        voice = voice_map.get(voice_choice, "zh-CN-XiaoxiaoNeural")
        output_file = await generate_voice_edge_tts(text, voice)

        if output_file:
            play_choice = input("\n🔊 是否播放音频? (y/n，直接回车播放): ").strip().lower()
            if play_choice != 'n':
                play_audio_mac(output_file)

    elif choice == "3":
        # 对比多个声音
        await demo_multiple_voices(text)
        print("\n✅ 所有声音已生成，请到 output/ 目录查看对比")

    print("\n" + "=" * 80)
    print("💡 提示:")
    print("   - 生成的音频文件在 output/ 目录")
    print("   - 可以用任何音频播放器打开")
    print("   - Edge-TTS 完全免费，音质接近真人")
    print("   - 适合用于直播、视频配音等场景")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(main())
