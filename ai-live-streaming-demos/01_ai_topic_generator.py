#!/usr/bin/env python3
"""
Demo 1: AI生成直播话题
展示如何用AI自动生成直播内容
"""

import os
import json
from datetime import datetime

# 方案1: 使用OpenAI API（需要API key）
def generate_with_openai(topic="美食"):
    """使用OpenAI生成话题"""
    try:
        import openai

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("⚠️  未设置OPENAI_API_KEY环境变量")
            return None

        client = openai.OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "你是一个专业的直播主播，擅长吸引观众。"},
                {"role": "user", "content": f"生成3个关于{topic}的有趣直播话题，每个话题包含：标题、开场白、3个讨论点。用JSON格式返回。"}
            ],
            temperature=0.8
        )

        return response.choices[0].message.content

    except ImportError:
        print("⚠️  请先安装: pip3 install openai")
        return None
    except Exception as e:
        print(f"❌ OpenAI调用失败: {e}")
        return None


# 方案2: 使用Claude API（需要API key）
def generate_with_claude(topic="美食"):
    """使用Claude生成话题"""
    try:
        import anthropic

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            print("⚠️  未设置ANTHROPIC_API_KEY环境变量")
            return None

        client = anthropic.Anthropic(api_key=api_key)

        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": f"你是一个专业的直播主播。生成3个关于{topic}的有趣直播话题，每个话题包含：标题、开场白、3个讨论点。用JSON格式返回。"
                }
            ]
        )

        return message.content[0].text

    except ImportError:
        print("⚠️  请先安装: pip3 install anthropic")
        return None
    except Exception as e:
        print(f"❌ Claude调用失败: {e}")
        return None


# 方案3: 本地模板（无需API，免费）
def generate_with_template(topic="美食"):
    """使用本地模板生成话题（演示用）"""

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
            },
            {
                "title": "10分钟快手菜：上班族的救星",
                "opening": "打工人们！下班回家又累又饿？今天教大家几道10分钟就能搞定的快手菜，简单又好吃！",
                "points": [
                    "必备的5种万能调料",
                    "3道快手菜详细步骤",
                    "如何用最少的食材做最多的变化"
                ]
            }
        ],
        "科技": [
            {
                "title": "AI时代来临：哪些工作会被取代？",
                "opening": "各位观众好！AI发展太快了，今天我们来聊聊哪些工作可能被AI取代，以及我们该如何应对？",
                "points": [
                    "最容易被AI取代的5类工作",
                    "AI时代最有价值的技能是什么",
                    "普通人如何拥抱AI时代"
                ]
            }
        ],
        "娱乐": [
            {
                "title": "热剧解析：最近爆火的剧值得追吗？",
                "opening": "剧荒的家人们看过来！最近有部剧火遍全网，今天给大家深度解析一下！",
                "points": [
                    "剧情设定有哪些亮点和槽点",
                    "演员演技在线吗？讨论度最高的角色",
                    "值不值得熬夜追？给出追剧建议"
                ]
            }
        ]
    }

    # 获取话题，如果没有则用默认
    topics = templates.get(topic, templates["美食"])

    return {
        "topic": topic,
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "method": "本地模板",
        "contents": topics
    }


def main():
    print("=" * 60)
    print("🎬 AI直播话题生成器 Demo")
    print("=" * 60)
    print()

    # 选择话题
    topic = input("请输入直播主题（美食/科技/娱乐，直接回车默认'美食'）: ").strip()
    if not topic:
        topic = "美食"

    print(f"\n正在生成关于【{topic}】的直播话题...\n")

    # 尝试不同方案
    result = None

    # 先尝试Claude
    print("🤖 尝试使用 Claude API...")
    result = generate_with_claude(topic)

    # 如果Claude失败，尝试OpenAI
    if not result:
        print("🤖 尝试使用 OpenAI API...")
        result = generate_with_openai(topic)

    # 如果都失败，使用本地模板
    if not result:
        print("📝 使用本地模板生成...")
        result = generate_with_template(topic)

    # 输出结果
    print("\n" + "=" * 60)
    print("✅ 生成结果:")
    print("=" * 60)

    if isinstance(result, dict):
        # 本地模板结果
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
        # API结果
        print(result)

    # 保存到文件
    os.makedirs("output", exist_ok=True)
    output_file = f"output/topics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(output_file, 'w', encoding='utf-8') as f:
        if isinstance(result, dict):
            json.dump(result, f, ensure_ascii=False, indent=2)
        else:
            f.write(result)

    print(f"\n💾 结果已保存到: {output_file}")
    print("\n" + "=" * 60)
    print("💡 提示: 你可以根据这些话题继续生成详细的直播脚本")
    print("=" * 60)


if __name__ == "__main__":
    main()
