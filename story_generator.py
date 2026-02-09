#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
历史人物故事生成器
支持多个AI服务：阿里云通义千问（推荐）、Claude
"""

import random
from config import AI_PROVIDER, DASHSCOPE_API_KEY, CLAUDE_API_KEY, STORY_STYLE, STORY_LENGTH

class StoryGenerator:
    def __init__(self):
        self.provider = AI_PROVIDER

        # 历史人物库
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

        # 初始化对应的客户端
        if self.provider == "dashscope":
            self._init_dashscope()
        elif self.provider == "anthropic":
            self._init_anthropic()
        else:
            raise ValueError(f"不支持的 AI 服务: {self.provider}")

    def _init_dashscope(self):
        """初始化阿里云通义千问"""
        try:
            import dashscope
            dashscope.api_key = DASHSCOPE_API_KEY
            self.dashscope = dashscope
            print(f"✅ 使用阿里云通义千问")
        except ImportError:
            raise ImportError("请安装 dashscope: pip install dashscope")

    def _init_anthropic(self):
        """初始化 Claude"""
        try:
            import anthropic
            self.anthropic_client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
            print(f"✅ 使用 Claude AI")
        except ImportError:
            raise ImportError("请安装 anthropic: pip install anthropic")

    def generate_daily_story(self):
        """生成每日历史人物故事"""
        # 随机选择一个历史人物
        figure = random.choice(self.historical_figures)

        # 构建提示词
        style_prompt = self.style_prompts.get(STORY_STYLE, self.style_prompts["inspirational"])
        length_req = self.length_requirements.get(STORY_LENGTH, self.length_requirements["medium"])

        prompt = f"""请为我生成一个关于历史人物「{figure}」的故事。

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
            if self.provider == "dashscope":
                story = self._generate_with_dashscope(prompt)
            elif self.provider == "anthropic":
                story = self._generate_with_anthropic(prompt)
            else:
                raise ValueError(f"不支持的 AI 服务: {self.provider}")

            print(f"✅ 故事生成成功！")
            return story

        except Exception as e:
            print(f"❌ 故事生成失败: {e}")
            return None

    def _generate_with_dashscope(self, prompt):
        """使用阿里云通义千问生成故事"""
        from dashscope import Generation

        response = Generation.call(
            model='qwen-turbo',  # 或使用 'qwen-plus', 'qwen-max'
            prompt=prompt,
            max_tokens=1500,
            temperature=0.8
        )

        if response.status_code == 200:
            return response.output.text
        else:
            raise Exception(f"通义千问 API 错误: {response.message}")

    def _generate_with_anthropic(self, prompt):
        """使用 Claude 生成故事"""
        response = self.anthropic_client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text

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
