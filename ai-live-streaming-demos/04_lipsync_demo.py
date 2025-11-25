#!/usr/bin/env python3
"""
Demo 4: 嘴型同步演示
展示如何根据语音自动生成对应的嘴型动画
（简化版本，真实项目推荐用 VTube Studio）
"""

import os
import wave
import numpy as np
from PIL import Image, ImageDraw


class SimpleLipSync:
    """简单的嘴型同步"""

    def __init__(self):
        self.mouth_shapes = {
            'closed': self._draw_mouth_closed,
            'slightly_open': self._draw_mouth_slightly_open,
            'open': self._draw_mouth_open,
            'wide_open': self._draw_mouth_wide_open,
        }

    def _draw_mouth_closed(self, draw, center_x, center_y):
        """闭嘴"""
        draw.line(
            [center_x - 40, center_y, center_x + 40, center_y],
            fill=(200, 50, 50), width=3
        )

    def _draw_mouth_slightly_open(self, draw, center_x, center_y):
        """微开"""
        draw.ellipse(
            [center_x - 30, center_y - 8, center_x + 30, center_y + 8],
            fill=(200, 50, 50)
        )

    def _draw_mouth_open(self, draw, center_x, center_y):
        """张开"""
        draw.ellipse(
            [center_x - 35, center_y - 15, center_x + 35, center_y + 15],
            fill=(200, 50, 50)
        )

    def _draw_mouth_wide_open(self, draw, center_x, center_y):
        """大张"""
        draw.ellipse(
            [center_x - 40, center_y - 20, center_x + 40, center_y + 20],
            fill=(200, 50, 50)
        )

    def analyze_audio_volume(self, audio_file):
        """分析音频音量，生成嘴型序列"""

        try:
            # 读取音频文件
            with wave.open(audio_file, 'rb') as wav_file:
                # 获取音频参数
                n_channels = wav_file.getnchannels()
                sampwidth = wav_file.getsampwidth()
                framerate = wav_file.getframerate()
                n_frames = wav_file.getnframes()

                # 读取所有帧
                audio_data = wav_file.readframes(n_frames)

                # 转换为numpy数组
                if sampwidth == 2:
                    audio_array = np.frombuffer(audio_data, dtype=np.int16)
                else:
                    audio_array = np.frombuffer(audio_data, dtype=np.int8)

                # 如果是立体声，转为单声道
                if n_channels == 2:
                    audio_array = audio_array.reshape(-1, 2).mean(axis=1)

                # 计算每帧的音量
                # 每30帧取一次样本（约30fps）
                samples_per_frame = framerate // 30
                n_animation_frames = len(audio_array) // samples_per_frame

                volumes = []
                for i in range(n_animation_frames):
                    start = i * samples_per_frame
                    end = start + samples_per_frame
                    frame_data = audio_array[start:end]

                    # 计算RMS音量
                    volume = np.sqrt(np.mean(frame_data ** 2))
                    volumes.append(volume)

                return volumes, framerate

        except Exception as e:
            print(f"❌ 音频分析失败: {e}")
            return None, None

    def volume_to_mouth_shape(self, volume, max_volume):
        """根据音量决定嘴型"""

        if max_volume == 0:
            return 'closed'

        # 归一化音量
        normalized = volume / max_volume

        if normalized < 0.1:
            return 'closed'
        elif normalized < 0.3:
            return 'slightly_open'
        elif normalized < 0.6:
            return 'open'
        else:
            return 'wide_open'

    def create_frame_with_mouth(self, mouth_shape, width=800, height=600):
        """创建带有指定嘴型的帧"""

        # 创建画布
        img = Image.new('RGB', (width, height), color=(240, 240, 250))
        draw = ImageDraw.Draw(img)

        center_x = width // 2
        center_y = height // 2

        # 头部
        head_radius = 150
        draw.ellipse(
            [center_x - head_radius, center_y - head_radius,
             center_x + head_radius, center_y + head_radius],
            fill=(255, 220, 200),
            outline=(200, 180, 160),
            width=3
        )

        # 眼睛
        eye_y = center_y - 40
        for eye_x in [center_x - 50, center_x + 50]:
            draw.ellipse(
                [eye_x - 15, eye_y - 15, eye_x + 15, eye_y + 15],
                fill=(0, 0, 0)
            )
            draw.ellipse(
                [eye_x - 5, eye_y - 8, eye_x + 3, eye_y],
                fill=(255, 255, 255)
            )

        # 眉毛
        eyebrow_y = center_y - 80
        for eye_x in [center_x - 50, center_x + 50]:
            draw.arc(
                [eye_x - 30, eyebrow_y - 10, eye_x + 30, eyebrow_y + 10],
                start=180, end=360,
                fill=(100, 70, 50), width=3
            )

        # 嘴巴（根据嘴型）
        mouth_y = center_y + 50
        mouth_func = self.mouth_shapes.get(mouth_shape, self._draw_mouth_closed)
        mouth_func(draw, center_x, mouth_y)

        return img

    def generate_lipsync_animation(self, audio_file, output_dir="output/lipsync_frames"):
        """根据音频生成嘴型同步动画"""

        print("🎵 分析音频文件...")

        # 分析音频
        volumes, framerate = self.analyze_audio_volume(audio_file)

        if volumes is None:
            return None

        max_volume = max(volumes) if volumes else 1
        print(f"   音频帧率: {framerate} Hz")
        print(f"   动画帧数: {len(volumes)}")

        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)

        # 生成每一帧
        print(f"\n🎬 生成嘴型同步动画...")

        mouth_shape_stats = {'closed': 0, 'slightly_open': 0, 'open': 0, 'wide_open': 0}

        for i, volume in enumerate(volumes):
            # 决定嘴型
            mouth_shape = self.volume_to_mouth_shape(volume, max_volume)
            mouth_shape_stats[mouth_shape] += 1

            # 生成帧
            img = self.create_frame_with_mouth(mouth_shape)
            img.save(f"{output_dir}/frame_{i:04d}.png")

            if (i + 1) % 50 == 0:
                print(f"   进度: {i + 1}/{len(volumes)}")

        print(f"\n✅ 共生成 {len(volumes)} 帧")
        print(f"📁 保存位置: {output_dir}/")

        # 显示嘴型统计
        print(f"\n📊 嘴型统计:")
        for shape, count in mouth_shape_stats.items():
            percentage = (count / len(volumes)) * 100
            print(f"   {shape}: {count} 帧 ({percentage:.1f}%)")

        return len(volumes), output_dir


def create_video_from_frames_with_audio(frame_dir, audio_file, output_file="output/lipsync_video.mp4", fps=30):
    """将帧和音频合成视频"""

    try:
        import cv2

        frames = sorted([f for f in os.listdir(frame_dir) if f.endswith('.png')])

        if not frames:
            print("❌ 没有找到帧文件")
            return None

        # 读取第一帧获取尺寸
        first_frame = cv2.imread(os.path.join(frame_dir, frames[0]))
        height, width, _ = first_frame.shape

        # 创建临时无音频视频
        temp_video = output_file.replace('.mp4', '_temp.mp4')
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(temp_video, fourcc, fps, (width, height))

        print(f"\n🎥 生成视频（无音频）...")

        for frame_file in frames:
            frame_path = os.path.join(frame_dir, frame_file)
            frame = cv2.imread(frame_path)
            out.write(frame)

        out.release()

        # 使用 ffmpeg 合并音频（如果可用）
        try:
            import subprocess

            print(f"🔊 合并音频...")

            cmd = [
                'ffmpeg', '-y',
                '-i', temp_video,
                '-i', audio_file,
                '-c:v', 'copy',
                '-c:a', 'aac',
                '-strict', 'experimental',
                output_file
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                # 删除临时文件
                os.remove(temp_video)
                print(f"\n✅ 视频已生成: {output_file}")
                return output_file
            else:
                print(f"\n⚠️  ffmpeg合并失败，保留无音频视频: {temp_video}")
                return temp_video

        except FileNotFoundError:
            print(f"\n⚠️  未找到 ffmpeg，保留无音频视频: {temp_video}")
            print("   安装 ffmpeg: brew install ffmpeg")
            return temp_video

    except ImportError:
        print("❌ 请先安装: pip3 install opencv-python")
        return None
    except Exception as e:
        print(f"❌ 视频生成失败: {e}")
        return None


async def generate_demo_audio():
    """生成演示用音频"""
    try:
        import edge_tts

        text = "大家好！欢迎来到我的直播间。今天我要和大家分享一些非常有趣的内容。"

        output_file = "output/demo_audio.mp3"
        os.makedirs("output", exist_ok=True)

        print("🎙️  生成演示音频...")
        communicate = edge_tts.Communicate(text, "zh-CN-XiaoxiaoNeural")
        await communicate.save(output_file)

        print(f"✅ 音频已生成: {output_file}")
        return output_file

    except ImportError:
        print("❌ 请先安装: pip3 install edge-tts")
        return None


async def main():
    import asyncio

    print("=" * 80)
    print("💋 嘴型同步 Demo")
    print("=" * 80)
    print()

    # 询问是否有音频文件
    print("请选择音频来源：")
    print("1. 使用已有音频文件（.mp3 或 .wav）")
    print("2. 生成演示音频（需要 edge-tts）")
    print()

    choice = input("请输入选项 (1-2，直接回车默认2): ").strip()

    audio_file = None

    if choice == "1":
        audio_path = input("请输入音频文件路径: ").strip()
        if os.path.exists(audio_path):
            # 如果是mp3，尝试转换为wav（wave库只支持wav）
            if audio_path.endswith('.mp3'):
                print("⚠️  检测到MP3文件，嘴型同步需要WAV格式")
                print("💡 请使用在线工具或ffmpeg转换: ffmpeg -i input.mp3 output.wav")

                convert = input("是否尝试用ffmpeg自动转换? (y/n): ").strip().lower()
                if convert == 'y':
                    try:
                        import subprocess
                        wav_file = audio_path.replace('.mp3', '.wav')
                        subprocess.run(['ffmpeg', '-y', '-i', audio_path, wav_file], check=True)
                        audio_file = wav_file
                        print(f"✅ 转换成功: {wav_file}")
                    except:
                        print("❌ 转换失败")
                        return
            else:
                audio_file = audio_path
        else:
            print("❌ 文件不存在")
            return
    else:
        audio_file = await generate_demo_audio()
        if not audio_file:
            return

        # 转换mp3为wav
        print("\n🔄 转换音频格式...")
        try:
            import subprocess
            wav_file = audio_file.replace('.mp3', '.wav')
            subprocess.run(['ffmpeg', '-y', '-i', audio_file, wav_file],
                         capture_output=True, check=True)
            audio_file = wav_file
            print(f"✅ 转换完成: {wav_file}")
        except Exception as e:
            print(f"❌ 需要 ffmpeg 来转换音频格式")
            print("   安装命令: brew install ffmpeg")
            return

    # 生成嘴型同步动画
    lipsync = SimpleLipSync()
    frame_count, frame_dir = lipsync.generate_lipsync_animation(audio_file)

    if frame_count:
        # 询问是否生成视频
        make_video = input("\n🎬 是否生成视频? (y/n，直接回车生成): ").strip().lower()

        if make_video != 'n':
            video_file = create_video_from_frames_with_audio(frame_dir, audio_file)

            if video_file:
                # 尝试播放
                try:
                    import subprocess
                    play = input("\n▶️  是否播放视频? (y/n，直接回车播放): ").strip().lower()
                    if play != 'n':
                        subprocess.run(["open", video_file])
                        print("🎥 已打开视频")
                except:
                    print(f"💡 请手动打开: {video_file}")

    print("\n" + "=" * 80)
    print("💡 说明:")
    print("   - 这是简化的嘴型同步演示")
    print("   - 通过分析音频音量来决定嘴型")
    print("   - 真实项目推荐使用 VTube Studio，它有:")
    print("     • 更精确的嘴型识别")
    print("     • 实时处理能力")
    print("     • 更自然的过渡动画")
    print("=" * 80)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
