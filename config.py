# 飞书历史故事机器人配置文件
import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# AI 配置（支持多个AI服务）
AI_PROVIDER = os.getenv("AI_PROVIDER", "dashscope")  # dashscope (通义千问) 或 anthropic (Claude)

# 阿里云通义千问配置（推荐，国内访问稳定）
DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")

# Claude API 配置（备用）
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
