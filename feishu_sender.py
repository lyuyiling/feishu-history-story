#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书消息发送器
支持通过 Webhook 或飞书应用发送消息
"""

import requests
import json
from config import FEISHU_WEBHOOK_URL, FEISHU_APP_ID, FEISHU_APP_SECRET

class FeishuSender:
    def __init__(self):
        self.webhook_url = FEISHU_WEBHOOK_URL
        self.app_id = FEISHU_APP_ID
        self.app_secret = FEISHU_APP_SECRET

    def send_via_webhook(self, content):
        """通过 Webhook 发送消息（推荐方式）"""
        if not self.webhook_url:
            print("❌ 错误：未配置 FEISHU_WEBHOOK_URL")
            return False

        # 飞书消息格式
        message = {
            "msg_type": "text",
            "content": {
                "text": content
            }
        }

        try:
            response = requests.post(
                self.webhook_url,
                headers={"Content-Type": "application/json"},
                data=json.dumps(message)
            )

            if response.status_code == 200:
                result = response.json()
                if result.get("code") == 0:
                    print("✅ 消息发送成功！")
                    return True
                else:
                    print(f"❌ 发送失败：{result.get('msg')}")
                    return False
            else:
                print(f"❌ 请求失败，状态码：{response.status_code}")
                return False

        except Exception as e:
            print(f"❌ 发送异常：{e}")
            return False

    def send_via_app(self, content, user_id):
        """通过飞书应用发送消息（需要配置应用）"""
        if not self.app_id or not self.app_secret:
            print("❌ 错误：未配置飞书应用信息")
            return False

        # TODO: 实现飞书应用发送逻辑
        # 1. 获取 tenant_access_token
        # 2. 发送消息
        print("⚠️  飞书应用发送功能待实现")
        return False

    def send_story(self, story_content):
        """发送故事（自动选择发送方式）"""
        print("\n📤 准备发送故事到飞书...")

        if self.webhook_url:
            return self.send_via_webhook(story_content)
        elif self.app_id and self.app_secret:
            return self.send_via_app(story_content, user_id=None)
        else:
            print("❌ 错误：未配置任何飞书发送方式")
            print("请在 config.py 中配置 FEISHU_WEBHOOK_URL 或飞书应用信息")
            return False

if __name__ == "__main__":
    # 测试发送
    sender = FeishuSender()

    test_message = """📖 今日历史人物：测试

这是一条测试消息。

💡 今日思考：测试成功！"""

    sender.send_story(test_message)
