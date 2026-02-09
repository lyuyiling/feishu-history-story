#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
历史人物故事生成器
使用 Claude API 生成每日历史人物故事
"""

import anthropic
from config import CLAUDE_API_KEY, STORY_STYLE, STORY_LENGTH
from datetime import datetime
import random

class StoryGenerator:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

        # 历史人物库（可扩展）
        self.historical_figures = [
            "苏格拉底", "孔子", "亚历山大大帝", "秦始皇", "凯撒",
            "诸葛亮", "成吉思汗", "达芬奇", "牛顿", "拿破仑",
            "林肯", "居里夫人", "爱因斯坦", "甘地", "曼德拉",
            "屈原", "司马迁", "李白", "苏轼", "王阳明",
            "岳飞", "文天祥", "郑和", "李时珍", "曹雪芹"
        ]

        # 故事风格模板
        self.style_prompts = {
            "inspirational": "请以励志、激励人心的角度讲述",
            "educational": "请以教育、知识传播的角度讲述",
            "entertaining": "请以有趣、引人入胜的角度讲述"
        }

        # 故事长度要求
        self.length_requirements = {
            "short": "约200字",
            "medium": "约400字",
            "long": "约600字"
        }

    def generate_daily_story(self):
        """生成每日历史人物故事"""
        # 随机选择一个历史人物
        figure = random.choice(self.historical_figures)

        # 构建提示词
        style_prompt = self.style_prompts.get(STORY_STYLE, self.style_prompts["inspirational"])
        length_req = self.length_requirements.get(STORY_LENGTH, self.length_requirements["medium"])

        prompt = f"""
请为我生成一个关于历史人物「{figure}」的故事。

要求：
1. {style_prompt}
2. 篇幅：{length_req}
3. 重点讲述一个具体的历史事件或人物品质
4. 语言生动、通俗易懂
5. 结尾加上一句启发性的思考或感悟

请用以下格式输出：

📖 今日历史人物：{figure}

[故事正文]

💡 今日思考：[一句启发性的话]
"""

        print(f"🤔 正在生成关于{figure}的故事...")

        try:
            response = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )

            story = response.content[0].text
            print(f"✅ 故事生成成功！")
            return story

        except Exception as e:
            print(f"❌ 故事生成失败: {e}")
            return None

    def test_generate(self):
        """测试生成故事"""
        story = self.generate_daily_story()
        if story:
            print("\n" + "="*50)
            print(story)
            print("="*50)
        return story

if __name__ == "__main__":
    # 测试生成故事
    generator = StoryGenerator()
    generator.test_generate()
