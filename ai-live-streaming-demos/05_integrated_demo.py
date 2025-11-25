#!/usr/bin/env python3
"""
Demo 5: 整合演示
展示如何将所有模块整合在一起
AI生成话题 → 转语音 → 生成嘴型同步视频
"""

import os
import asyncio
from datetime import datetime


async def integrated_workflow():
    """完整的工作流程演示"""

    print("=" * 80)
    print("🎬 AI直播整合演示")
    print("=" * 80)
    print()
    print("这个demo将展示完整流程：")
    print("1. AI生成直播话题")
    print("2. 将话题转换成语音")
    print("3. 生成带嘴型同步的视频")
    print()

    # 创建输出目录
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_dir = f"output/integrated_{timestamp}"
    os.makedirs(output_dir, exist_ok=True)

    # ========================================
    # 步骤 1: 生成话题
    # ========================================
    print("\n" + "=" * 80)
    print("📝 步骤 1: AI生成直播话题")
    print("=" * 80)

    # 使用简单模板（无需API）
    topic_content = """大家好！欢迎来到我的直播间。
今天我们要聊一个非常有趣的话题。
你知道吗？AI技术发展得太快了。
现在AI不仅能写文章，还能生成视频、音乐。
甚至可以像我这样做直播！
是不是很神奇？你们觉得AI会取代人类吗？
欢迎在评论区告诉我你的想法！"""

    print(f"\n生成的内容：\n{topic_content}\n")

    # 保存话题
    topic_file = f"{output_dir}/topic.txt"
    with open(topic_file, 'w', encoding='utf-8') as f:
        f.write(topic_content)

    print(f"✅ 话题已保存: {topic_file}")

    # ========================================
    # 步骤 2: 生成语音
    # ========================================
    print("\n" + "=" * 80)
    print("🎙️  步骤 2: 生成语音")
    print("=" * 80)

    try:
        import edge_tts

        voice = "zh-CN-XiaoxiaoNeural"
        audio_file = f"{output_dir}/speech.mp3"

        print(f"正在生成语音（使用 {voice}）...")

        communicate = edge_tts.Communicate(topic_content, voice)
        await communicate.save(audio_file)

        print(f"✅ 语音已生成: {audio_file}")

        # 播放音频（可选）
        play_audio = input("\n🔊 是否播放音频? (y/n，直接回车跳过): ").strip().lower()
        if play_audio == 'y':
            try:
                import subprocess
                subprocess.run(["afplay", audio_file])
            except:
                print("播放失败，请手动打开文件")

    except ImportError:
        print("❌ 未安装 edge-tts，跳过语音生成")
        print("   安装: pip3 install edge-tts")
        audio_file = None

    # ========================================
    # 步骤 3: 转换音频格式
    # ========================================
    if audio_file:
        print("\n" + "=" * 80)
        print("🔄 步骤 3: 转换音频格式（MP3 → WAV）")
        print("=" * 80)

        wav_file = f"{output_dir}/speech.wav"

        try:
            import subprocess
            print("正在转换...")
            subprocess.run(
                ['ffmpeg', '-y', '-i', audio_file, wav_file],
                capture_output=True,
                check=True
            )
            print(f"✅ 转换完成: {wav_file}")
        except FileNotFoundError:
            print("⚠️  未找到 ffmpeg")
            print("   安装: brew install ffmpeg")
            wav_file = None
        except Exception as e:
            print(f"❌ 转换失败: {e}")
            wav_file = None

    # ========================================
    # 步骤 4: 生成嘴型同步动画
    # ========================================
    if audio_file and wav_file:
        print("\n" + "=" * 80)
        print("🎭 步骤 4: 生成嘴型同步动画")
        print("=" * 80)

        try:
            # 导入嘴型同步模块
            import sys
            import wave
            import numpy as np
            from PIL import Image, ImageDraw

            # 简化版嘴型同步
            print("分析音频...")

            with wave.open(wav_file, 'rb') as wav:
                framerate = wav.getframerate()
                n_frames = wav.getnframes()
                audio_data = wav.readframes(n_frames)
                audio_array = np.frombuffer(audio_data, dtype=np.int16)

                # 计算每帧音量
                samples_per_frame = framerate // 30  # 30 FPS
                n_animation_frames = len(audio_array) // samples_per_frame

                print(f"生成 {n_animation_frames} 帧动画...")

                frame_dir = f"{output_dir}/frames"
                os.makedirs(frame_dir, exist_ok=True)

                # 生成前60帧作为演示（约2秒）
                demo_frames = min(60, n_animation_frames)

                for i in range(demo_frames):
                    # 创建简单的帧
                    img = Image.new('RGB', (800, 600), color=(240, 240, 250))
                    draw = ImageDraw.Draw(img)

                    # 头部
                    draw.ellipse([250, 150, 550, 450], fill=(255, 220, 200), outline=(200, 180, 160), width=3)

                    # 眼睛
                    draw.ellipse([330, 250, 360, 280], fill=(0, 0, 0))
                    draw.ellipse([440, 250, 470, 280], fill=(0, 0, 0))

                    # 根据音量决定嘴型
                    start = i * samples_per_frame
                    end = start + samples_per_frame
                    if end <= len(audio_array):
                        frame_data = audio_array[start:end]
                        volume = np.sqrt(np.mean(frame_data ** 2))

                        # 简单的嘴型
                        mouth_size = min(int(volume / 100), 30)
                        draw.ellipse([370, 350, 430, 350 + mouth_size], fill=(200, 50, 50))

                    img.save(f"{frame_dir}/frame_{i:04d}.png")

                print(f"✅ 生成了 {demo_frames} 帧（演示用）")

                # 合成视频
                print("\n生成视频...")

                try:
                    import cv2

                    video_file = f"{output_dir}/final_video.mp4"
                    temp_video = f"{output_dir}/temp_video.mp4"

                    # 创建视频
                    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                    out = cv2.VideoWriter(temp_video, fourcc, 30, (800, 600))

                    for i in range(demo_frames):
                        frame = cv2.imread(f"{frame_dir}/frame_{i:04d}.png")
                        out.write(frame)

                    out.release()

                    # 合并音频
                    print("合并音频...")
                    import subprocess
                    subprocess.run([
                        'ffmpeg', '-y',
                        '-i', temp_video,
                        '-i', audio_file,
                        '-t', str(demo_frames / 30),  # 只取前几秒
                        '-c:v', 'copy',
                        '-c:a', 'aac',
                        video_file
                    ], capture_output=True, check=True)

                    os.remove(temp_video)

                    print(f"\n✅ 视频已生成: {video_file}")

                    # 播放视频
                    play_video = input("\n▶️  是否播放视频? (y/n，直接回车播放): ").strip().lower()
                    if play_video != 'n':
                        try:
                            import subprocess
                            subprocess.run(["open", video_file])
                            print("🎥 已打开视频")
                        except:
                            print(f"💡 请手动打开: {video_file}")

                except ImportError:
                    print("⚠️  需要安装 opencv-python 来生成视频")
                except Exception as e:
                    print(f"❌ 视频生成失败: {e}")

        except Exception as e:
            print(f"❌ 动画生成失败: {e}")

    # ========================================
    # 总结
    # ========================================
    print("\n" + "=" * 80)
    print("🎉 整合演示完成！")
    print("=" * 80)
    print(f"\n📁 所有文件已保存到: {output_dir}/")
    print("\n包含内容：")
    print("  - topic.txt: AI生成的话题")
    print("  - speech.mp3: 语音文件")
    print("  - speech.wav: WAV格式音频")
    print("  - final_video.mp4: 嘴型同步视频（如果生成成功）")
    print()

    print("=" * 80)
    print("💡 下一步建议：")
    print("=" * 80)
    print()
    print("1. 【提升画面质量】")
    print("   - 使用 VRoid Studio 创建专业3D模型")
    print("   - 下载: https://vroid.com/studio")
    print()
    print("2. 【实时驱动模型】")
    print("   - 使用 VTube Studio 驱动3D模型")
    print("   - 下载: https://denchisoft.com/")
    print()
    print("3. 【直播推流】")
    print("   - 使用 OBS Studio 推流到抖音")
    print("   - 下载: https://obsproject.com/")
    print()
    print("4. 【自动化直播】")
    print("   - 使用这些demo的代码")
    print("   - 定时生成话题和语音")
    print("   - 通过虚拟音频输入到 VTube Studio")
    print()
    print("=" * 80)


def main():
    """主函数"""
    try:
        asyncio.run(integrated_workflow())
    except KeyboardInterrupt:
        print("\n\n⚠️  用户中断")
    except Exception as e:
        print(f"\n\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
