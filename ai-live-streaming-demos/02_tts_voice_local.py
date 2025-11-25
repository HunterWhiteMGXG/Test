#!/usr/bin/env python3
"""
Demo 2: 本地语音合成（完全离线）
使用 macOS 自带的 TTS，无需网络
"""

import os
import subprocess
from datetime import datetime


def generate_voice_macos(text, voice="Ting-Ting", output_file=None):
    """
    使用 macOS 自带的 say 命令生成语音（完全免费、离线）

    常用中文声音：
    - Ting-Ting: 女声（普通话）
    - Sin-ji: 女声（粤语）
    """

    if not output_file:
        output_file = f"output/voice_{datetime.now().strftime('%Y%m%d_%H%M%S')}.aiff"

    os.makedirs("output", exist_ok=True)

    print(f"🎙️  正在生成语音（使用 macOS 自带TTS）...")
    print(f"📝 文本: {text[:50]}...")
    print(f"🗣️  声音: {voice}")

    try:
        # 使用 say 命令生成语音
        subprocess.run([
            'say',
            '-v', voice,
            '-o', output_file,
            text
        ], check=True)

        print(f"✅ 语音已生成: {output_file}")

        # 转换为 mp3（如果有 ffmpeg）
        try:
            mp3_file = output_file.replace('.aiff', '.mp3')
            subprocess.run([
                'ffmpeg', '-y',
                '-i', output_file,
                mp3_file
            ], capture_output=True, check=True)

            print(f"✅ 已转换为 MP3: {mp3_file}")
            os.remove(output_file)  # 删除原始文件
            return mp3_file
        except:
            # 没有 ffmpeg，返回 aiff 文件
            return output_file

    except FileNotFoundError:
        print("❌ 这个功能需要 macOS 系统")
        return None
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        return None


def list_macos_voices():
    """列出 macOS 所有可用的声音"""
    try:
        result = subprocess.run(['say', '-v', '?'], capture_output=True, text=True)

        print("=" * 80)
        print("macOS 可用声音列表：")
        print("=" * 80)

        lines = result.stdout.strip().split('\n')
        chinese_voices = [line for line in lines if 'zh_' in line.lower()]

        if chinese_voices:
            print("\n中文声音：")
            for voice in chinese_voices:
                print(f"  {voice}")

        print(f"\n💡 共有 {len(lines)} 个声音可用")
        print("=" * 80)

    except Exception as e:
        print(f"❌ 获取失败: {e}")


def main():
    print("=" * 80)
    print("🎙️  本地语音合成 Demo（完全离线）")
    print("=" * 80)
    print()
    print("使用 macOS 自带的 TTS，无需网络、无需API")
    print()

    # 菜单
    print("请选择功能：")
    print("1. 生成语音")
    print("2. 查看所有可用声音")
    print()

    choice = input("请输入选项 (1-2，直接回车默认1): ").strip()
    if not choice:
        choice = "1"

    if choice == "2":
        list_macos_voices()
        return

    # 获取文本
    print("\n请输入要转换的文字（直接回车使用示例文本）:")
    text = input("> ").strip()

    if not text:
        text = "大家好！这是使用苹果电脑自带语音合成的演示。完全免费，完全离线。"

    print(f"\n📝 文本内容:\n{text}\n")

    # 生成语音
    output_file = generate_voice_macos(text)

    if output_file:
        # 播放
        play_choice = input("\n🔊 是否播放音频? (y/n，直接回车播放): ").strip().lower()
        if play_choice != 'n':
            try:
                subprocess.run(["afplay", output_file])
            except:
                print("播放失败")

    print("\n" + "=" * 80)
    print("💡 说明:")
    print("   - ✅ 完全免费")
    print("   - ✅ 完全离线")
    print("   - ✅ 无需安装任何依赖")
    print("   - ⚠️  音质略逊于 Edge-TTS")
    print("   - ⚠️  仅支持 macOS")
    print("=" * 80)


if __name__ == "__main__":
    main()
