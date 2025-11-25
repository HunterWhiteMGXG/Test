#!/usr/bin/env python3
"""
Demo 3: 简单的虚拟形象动画
展示一个简单的2D虚拟形象，模拟表情变化和动作
（这只是概念演示，真实项目建议用 VTube Studio + VRoid）
"""

import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import math


class SimpleAvatar:
    """简单的2D虚拟形象"""

    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.center_x = width // 2
        self.center_y = height // 2

    def create_frame(self, expression="neutral", blink=False):
        """创建一帧图像"""

        # 创建画布
        img = Image.new('RGB', (self.width, self.height), color=(240, 240, 250))
        draw = ImageDraw.Draw(img)

        # 头部（圆形）
        head_radius = 150
        head_color = (255, 220, 200)  # 肤色
        draw.ellipse(
            [
                self.center_x - head_radius,
                self.center_y - head_radius,
                self.center_x + head_radius,
                self.center_y + head_radius
            ],
            fill=head_color,
            outline=(200, 180, 160),
            width=3
        )

        # 眼睛
        eye_y = self.center_y - 40
        left_eye_x = self.center_x - 50
        right_eye_x = self.center_x + 50

        if blink:
            # 闭眼（线条）
            draw.line([left_eye_x - 20, eye_y, left_eye_x + 20, eye_y], fill=(0, 0, 0), width=3)
            draw.line([right_eye_x - 20, eye_y, right_eye_x + 20, eye_y], fill=(0, 0, 0), width=3)
        else:
            # 睁眼（圆形）
            eye_size = 15
            draw.ellipse([left_eye_x - eye_size, eye_y - eye_size,
                         left_eye_x + eye_size, eye_y + eye_size], fill=(0, 0, 0))
            draw.ellipse([right_eye_x - eye_size, eye_y - eye_size,
                         right_eye_x + eye_size, eye_y + eye_size], fill=(0, 0, 0))

            # 眼睛高光
            draw.ellipse([left_eye_x - 5, eye_y - 8,
                         left_eye_x + 3, eye_y], fill=(255, 255, 255))
            draw.ellipse([right_eye_x - 5, eye_y - 8,
                         right_eye_x + 3, eye_y], fill=(255, 255, 255))

        # 嘴巴（根据表情变化）
        mouth_y = self.center_y + 50

        if expression == "happy":
            # 微笑的嘴
            draw.arc(
                [self.center_x - 50, mouth_y - 20,
                 self.center_x + 50, mouth_y + 30],
                start=0, end=180,
                fill=(200, 50, 50), width=4
            )
        elif expression == "surprise":
            # 惊讶的嘴（O型）
            draw.ellipse(
                [self.center_x - 20, mouth_y - 15,
                 self.center_x + 20, mouth_y + 15],
                outline=(200, 50, 50), width=3
            )
        elif expression == "talking":
            # 说话的嘴（椭圆）
            draw.ellipse(
                [self.center_x - 30, mouth_y - 10,
                 self.center_x + 30, mouth_y + 10],
                fill=(200, 50, 50)
            )
        else:  # neutral
            # 中性的嘴（直线）
            draw.line(
                [self.center_x - 40, mouth_y,
                 self.center_x + 40, mouth_y],
                fill=(200, 50, 50), width=3
            )

        # 眉毛
        eyebrow_y = self.center_y - 80
        if expression == "surprise":
            # 惊讶时眉毛上扬
            eyebrow_y -= 10

        draw.arc([left_eye_x - 30, eyebrow_y - 10,
                 left_eye_x + 30, eyebrow_y + 10],
                start=180, end=360, fill=(100, 70, 50), width=3)
        draw.arc([right_eye_x - 30, eyebrow_y - 10,
                 right_eye_x + 30, eyebrow_y + 10],
                start=180, end=360, fill=(100, 70, 50), width=3)

        return img

    def create_animation_sequence(self, output_dir="output/avatar_frames"):
        """创建一系列动画帧"""

        os.makedirs(output_dir, exist_ok=True)

        sequences = [
            # (表情, 眨眼, 帧数, 描述)
            ("neutral", False, 30, "中性表情"),
            ("neutral", True, 5, "眨眼"),
            ("neutral", False, 10, "睁眼"),
            ("happy", False, 30, "微笑"),
            ("talking", False, 10, "说话-张嘴"),
            ("neutral", False, 5, "说话-闭嘴"),
            ("talking", False, 10, "说话-张嘴"),
            ("neutral", False, 5, "说话-闭嘴"),
            ("surprise", False, 20, "惊讶"),
            ("happy", False, 30, "开心"),
        ]

        print("🎬 正在生成动画帧...\n")

        frame_count = 0
        for expression, blink, frames, description in sequences:
            print(f"   生成: {description} ({frames}帧)")
            for i in range(frames):
                img = self.create_frame(expression, blink)
                img.save(f"{output_dir}/frame_{frame_count:04d}.png")
                frame_count += 1

        print(f"\n✅ 共生成 {frame_count} 帧")
        print(f"📁 保存位置: {output_dir}/")

        return frame_count, output_dir

    def create_comparison_image(self):
        """创建表情对比图"""

        expressions = [
            ("neutral", "中性"),
            ("happy", "开心"),
            ("surprise", "惊讶"),
            ("talking", "说话")
        ]

        # 创建大画布
        canvas_width = self.width * 2
        canvas_height = self.height * 2
        canvas = Image.new('RGB', (canvas_width, canvas_height), color=(255, 255, 255))

        positions = [
            (0, 0), (self.width, 0),
            (0, self.height), (self.width, self.height)
        ]

        for (expression, label), (x, y) in zip(expressions, positions):
            # 生成表情
            img = self.create_frame(expression)

            # 添加标签
            draw = ImageDraw.Draw(img)
            try:
                font = ImageFont.truetype("/System/Library/Fonts/STHeiti Light.ttc", 40)
            except:
                font = ImageFont.load_default()

            # 文字居中
            text_bbox = draw.textbbox((0, 0), label, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_x = (self.width - text_width) // 2

            draw.text((text_x, 30), label, fill=(50, 50, 50), font=font)

            # 粘贴到画布
            canvas.paste(img, (x, y))

        output_file = "output/avatar_expressions.png"
        canvas.save(output_file)

        print(f"✅ 表情对比图已生成: {output_file}")
        return output_file


def create_video_from_frames(frame_dir, output_file="output/avatar_animation.mp4", fps=30):
    """将帧序列转换为视频"""

    try:
        import cv2

        # 获取所有帧
        frames = sorted([f for f in os.listdir(frame_dir) if f.endswith('.png')])

        if not frames:
            print("❌ 没有找到帧文件")
            return None

        # 读取第一帧获取尺寸
        first_frame = cv2.imread(os.path.join(frame_dir, frames[0]))
        height, width, _ = first_frame.shape

        # 创建视频写入器
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_file, fourcc, fps, (width, height))

        print(f"\n🎥 正在生成视频...")
        print(f"   分辨率: {width}x{height}")
        print(f"   帧率: {fps} FPS")
        print(f"   总帧数: {len(frames)}")

        for frame_file in frames:
            frame_path = os.path.join(frame_dir, frame_file)
            frame = cv2.imread(frame_path)
            out.write(frame)

        out.release()

        # 计算视频时长
        duration = len(frames) / fps
        print(f"\n✅ 视频已生成: {output_file}")
        print(f"⏱️  时长: {duration:.2f}秒")

        return output_file

    except ImportError:
        print("\n⚠️  未安装 opencv-python，跳过视频生成")
        print("   如需生成视频，请安装: pip3 install opencv-python")
        return None
    except Exception as e:
        print(f"❌ 视频生成失败: {e}")
        return None


def main():
    print("=" * 80)
    print("🎭 简单虚拟形象 Demo")
    print("=" * 80)
    print()
    print("这是一个简化的2D虚拟形象演示")
    print("真实项目推荐使用: VRoid Studio + VTube Studio")
    print()

    # 创建虚拟形象
    avatar = SimpleAvatar(width=800, height=600)

    # 选项
    print("请选择功能：")
    print("1. 生成表情对比图")
    print("2. 生成动画序列（帧）")
    print("3. 生成动画视频（需要opencv）")
    print()

    choice = input("请输入选项 (1-3，直接回车默认1): ").strip()
    if not choice:
        choice = "1"

    os.makedirs("output", exist_ok=True)

    if choice == "1":
        # 生成表情对比图
        print("\n🎨 生成表情对比图...")
        output_file = avatar.create_comparison_image()

        # 尝试打开图片
        try:
            import subprocess
            subprocess.run(["open", output_file])
            print("🖼️  已自动打开图片")
        except:
            print(f"💡 请手动打开查看: {output_file}")

    elif choice == "2":
        # 生成动画帧
        frame_count, frame_dir = avatar.create_animation_sequence()
        print(f"\n💡 你可以用视频编辑软件导入这些帧生成动画")

    elif choice == "3":
        # 生成动画视频
        print("\n第一步: 生成动画帧...")
        frame_count, frame_dir = avatar.create_animation_sequence()

        print("\n第二步: 合成视频...")
        video_file = create_video_from_frames(frame_dir)

        if video_file:
            # 尝试播放视频
            try:
                import subprocess
                play_choice = input("\n🎬 是否播放视频? (y/n，直接回车播放): ").strip().lower()
                if play_choice != 'n':
                    subprocess.run(["open", video_file])
                    print("🎥 已自动打开视频")
            except:
                print(f"💡 请手动打开查看: {video_file}")

    print("\n" + "=" * 80)
    print("💡 说明:")
    print("   - 这只是简化演示，展示虚拟形象的基本概念")
    print("   - 真实直播建议使用:")
    print("     1. VRoid Studio 创建专业3D模型")
    print("     2. VTube Studio 实时驱动模型")
    print("     3. OBS 捕获画面推流")
    print("   - 这样可以获得更好的效果和实时性")
    print("=" * 80)


if __name__ == "__main__":
    main()
