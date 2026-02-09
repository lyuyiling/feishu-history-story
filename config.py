# 飞书历史故事机器人配置文件
import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# Claude API 配置
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")

# 飞书机器人配置
FEISHU_WEBHOOK_URL = os.getenv("FEISHU_WEBHOOK_URL")
FEISHU_APP_ID = os.getenv("FEISHU_APP_ID", "")
FEISHU_APP_SECRET = os.getenv("FEISHU_APP_SECRET", "")

# 定时任务配置
SEND_TIME = os.getenv("SEND_TIME", "12:00")

# 历史人物故事配置
STORY_STYLE = os.getenv("STORY_STYLE", "inspirational")
STORY_LENGTH = os.getenv("STORY_LENGTH", "medium")
