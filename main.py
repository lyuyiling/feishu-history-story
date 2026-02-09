#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书历史故事机器人 - 主程序
每天中午12点自动发送历史人物故事到飞书
"""

import schedule
import time
from datetime import datetime
from story_generator import StoryGenerator
from feishu_sender import FeishuSender
from config import SEND_TIME

class HistoryStoryBot:
    def __init__(self):
        self.story_generator = StoryGenerator()
        self.feishu_sender = FeishuSender()

    def send_daily_story(self):
        """发送每日故事"""
        print(f"\n{'='*60}")
        print(f"⏰ 定时任务触发 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}")

        # 1. 生成故事
        story = self.story_generator.generate_daily_story()

        if not story:
            print("❌ 故事生成失败，本次任务终止")
            return

        # 2. 发送到飞书
        success = self.feishu_sender.send_story(story)

        if success:
            print(f"🎉 今日故事已成功发送！")
        else:
            print(f"⚠️  故事发送失败")

        print(f"{'='*60}\n")

    def run_once(self):
        """立即执行一次（用于测试）"""
        print("🚀 立即执行模式")
        self.send_daily_story()

    def run_scheduled(self):
        """定时执行模式"""
        print(f"🤖 飞书历史故事机器人启动")
        print(f"⏰ 定时：每天 {SEND_TIME} 发送故事")
        print(f"🔄 按 Ctrl+C 停止程序")
        print(f"{'='*60}\n")

        # 设置定时任务
        schedule.every().day.at(SEND_TIME).do(self.send_daily_story)

        # 显示下次执行时间
        next_run = schedule.next_run()
        if next_run:
            print(f"📅 下次执行时间：{next_run.strftime('%Y-%m-%d %H:%M:%S')}\n")

        # 持续运行
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # 每分钟检查一次
        except KeyboardInterrupt:
            print("\n\n👋 程序已停止")

def main():
    bot = HistoryStoryBot()

    # 检查命令行参数
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        # 测试模式：立即执行一次
        bot.run_once()
    else:
        # 正常模式：定时执行
        bot.run_scheduled()

if __name__ == "__main__":
    main()
