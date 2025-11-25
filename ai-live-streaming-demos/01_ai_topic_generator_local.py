#!/usr/bin/env python3
"""
Demo 1: 使用本地大模型生成话题（完全离线）
支持 Ollama 等本地模型
"""

import os
import json
from datetime import datetime


def generate_with_ollama(topic="美食", model="qwen2.5:latest"):
    """
    使用 Ollama 本地大模型生成话题

    安装 Ollama:
    1. 访问 https://ollama.ai/
    2. 下载并安装
    3. 运行: ollama pull qwen2.5  # 下载中文模型
    """

    try:
        import subprocess
        import json

        prompt = f"""你是一个专业的直播主播。生成3个关于{topic}的有趣直播话题。

每个话题包含：
- title: 话题标题
- opening: 开场白
- points: 3个讨论要点（列表）

用JSON格式返回，格式如下：
{{
  "topics": [
    {{
      "title": "标题",
      "opening": "开场白",
      "points": ["要点1", "要点2", "要点3"]
    }}
  ]
}}
"""

        print(f"🤖 调用本地模型: {model}")
        print(f"📝 生成中，请稍候...")

        # 调用 Ollama
        result = subprocess.run(
            ['ollama', 'run', model, prompt],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:
            print("✅ 生成成功")
            return result.stdout
        else:
            print(f"❌ 生成失败: {result.stderr}")
            return None

    except FileNotFoundError:
        print("❌ 未找到 Ollama")
        print("   安装方法:")
        print("   1. 访问 https://ollama.ai/")
        print("   2. 下载并安装")
        print("   3. 运行: ollama pull qwen2.5")
        return None
    except subprocess.TimeoutExpired:
        print("❌ 生成超时")
        return None
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        return None


def generate_with_llamacpp(topic="美食", model_path="./models/qwen-7b.gguf"):
    """
    使用 llama.cpp 本地运行模型

    安装 llama-cpp-python:
    pip3 install llama-cpp-python
    """

    try:
        from llama_cpp import Llama

        if not os.path.exists(model_path):
            print(f"❌ 模型文件不存在: {model_path}")
            print("   请下载 GGUF 格式的模型")
            return None

        print(f"🤖 加载本地模型: {model_path}")
        print("   首次加载可能需要一些时间...")

        llm = Llama(model_path=model_path)

        prompt = f"作为直播主播，生成3个关于{topic}的有趣话题。每个话题包含标题、开场白和3个讨论点。"

        print("📝 生成中...")

        output = llm(
            prompt,
            max_tokens=512,
            temperature=0.8,
            stop=["</s>"]
        )

        result = output['choices'][0]['text']
        print("✅ 生成成功")
        return result

    except ImportError:
        print("❌ 未安装 llama-cpp-python")
        print("   安装: pip3 install llama-cpp-python")
        return None
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        return None


def generate_with_template(topic="美食"):
    """使用本地模板（无需任何依赖）"""

    templates = {
        "美食": [
            {
                "title": "深夜美食诱惑：那些让人流口水的宵夜",
                "opening": "大家好！现在是深夜11点，我知道屏幕前的你们肯定饿了吧？今天我们来聊聊那些让人欲罢不能的深夜美食！",
                "points": [
                    "为什么深夜的食物特别香？心理学角度分析",
                    "全国各地最受欢迎的宵夜TOP5",
                    "健康吃宵夜的3个小技巧"
                ]
            },
            {
                "title": "探店实录：这家网红餐厅值得去吗？",
                "opening": "家人们！今天给大家探了一家超火的网红餐厅，到底是真好吃还是智商税？马上揭晓！",
                "points": [
                    "环境装修打几分？拍照出片率分析",
                    "招牌菜品试吃体验，性价比如何",
                    "服务态度和就餐体验总结"
                ]
            }
        ],
        "科技": [
            {
                "title": "AI时代来临：普通人的机遇在哪里？",
                "opening": "各位好！AI发展太快了，今天聊聊普通人如何抓住AI时代的机遇！",
                "points": [
                    "AI工具让哪些工作变得更简单",
                    "学习AI需要什么基础",
                    "未来5年AI可能改变的行业"
                ]
            }
        ]
    }

    topics_list = templates.get(topic, templates["美食"])

    return {
        "topic": topic,
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "method": "本地模板（完全离线）",
        "contents": topics_list
    }


def main():
    print("=" * 80)
    print("🤖 本地AI话题生成器（完全离线）")
    print("=" * 80)
    print()

    # 选择方式
    print("请选择生成方式：")
    print("1. Ollama（推荐，需要安装）")
    print("2. llama.cpp（需要下载模型）")
    print("3. 本地模板（无需任何依赖）✅")
    print()

    method = input("请输入选项 (1-3，直接回车默认3): ").strip()
    if not method:
        method = "3"

    # 选择话题
    topic = input("\n请输入直播主题（美食/科技/娱乐，直接回车默认'美食'）: ").strip()
    if not topic:
        topic = "美食"

    print(f"\n正在生成关于【{topic}】的直播话题...\n")

    result = None

    if method == "1":
        result = generate_with_ollama(topic)
    elif method == "2":
        result = generate_with_ollama(topic)
    else:
        result = generate_with_template(topic)

    # 输出结果
    if result:
        print("\n" + "=" * 80)
        print("✅ 生成结果:")
        print("=" * 80)

        if isinstance(result, dict):
            print(f"\n📅 生成时间: {result['generated_at']}")
            print(f"🔧 生成方式: {result['method']}")
            print(f"📌 主题: {result['topic']}\n")

            for i, content in enumerate(result['contents'], 1):
                print(f"\n【话题 {i}】{content['title']}")
                print(f"\n开场白：\n{content['opening']}")
                print(f"\n讨论要点：")
                for j, point in enumerate(content['points'], 1):
                    print(f"  {j}. {point}")
                print("\n" + "-" * 60)
        else:
            print(result)

        # 保存
        os.makedirs("output", exist_ok=True)
        output_file = f"output/topics_local_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        with open(output_file, 'w', encoding='utf-8') as f:
            if isinstance(result, dict):
                json.dump(result, f, ensure_ascii=False, indent=2)
            else:
                f.write(result)

        print(f"\n💾 结果已保存到: {output_file}")

    print("\n" + "=" * 80)
    print("💡 本地模型说明:")
    print("=" * 80)
    print()
    print("【Ollama】（推荐）")
    print("  优点: 简单易用，自动管理模型")
    print("  安装: brew install ollama")
    print("  模型: ollama pull qwen2.5  # 中文模型，约4GB")
    print()
    print("【本地模板】")
    print("  优点: 完全离线，无需任何配置")
    print("  缺点: 内容固定，不够灵活")
    print()
    print("=" * 80)


if __name__ == "__main__":
    main()
