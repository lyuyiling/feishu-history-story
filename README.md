# 📖 飞书历史故事机器人

每天中午12点自动通过飞书分享一个历史人物故事，让你在午休时获得历史智慧的滋养。

## ✨ 功能特点

- 🤖 使用 Claude AI 实时生成历史人物故事
- ⏰ 每天定时自动发送（默认中午12点）
- 📱 支持飞书群机器人 Webhook
- 🎨 可自定义故事风格和长度
- 🌟 25+ 历史人物库，持续扩展

## 📋 前置要求

1. Python 3.7+
2. Claude API Key（已配置）
3. 飞书群机器人 Webhook URL

## 🚀 快速开始

### 1. 安装依赖

```bash
cd /Users/lvyiling/Playground/feishu-history-story
pip install -r requirements.txt
```

### 2. 创建飞书群机器人

#### 步骤：

1. 打开飞书，进入需要接收故事的群聊
2. 点击群设置 → 群机器人 → 添加机器人
3. 选择"自定义机器人"
4. 设置机器人名称（如：历史故事助手）和描述
5. 复制生成的 **Webhook URL**

#### Webhook URL 示例：
```
https://open.feishu.cn/open-apis/bot/v2/hook/xxxxxxxxxx
```

### 3. 配置项目

复制 `.env.example` 文件为 `.env`：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的实际配置：

```env
CLAUDE_API_KEY=your_claude_api_key_here
FEISHU_WEBHOOK_URL=https://open.feishu.cn/open-apis/bot/v2/hook/你的webhook地址
```

**⚠️ 注意**：`.env` 文件包含敏感信息，已被 `.gitignore` 忽略，不会提交到 Git。

其他可选配置（可在 `.env` 文件中添加）：
```env
SEND_TIME=12:00              # 发送时间
STORY_STYLE=inspirational    # 故事风格
STORY_LENGTH=medium          # 故事长度
```

### 4. 测试运行

```bash
# 测试故事生成
python story_generator.py

# 测试飞书发送
python feishu_sender.py

# 完整测试（立即发送一次）
python main.py test
```

### 5. 启动定时任务

```bash
python main.py
```

程序将在后台运行，每天定时发送故事。

## 🖥️ 部署到云服务器

### 方案 1：使用 nohup（简单）

```bash
nohup python main.py > bot.log 2>&1 &
```

### 方案 2：使用 systemd（推荐）

创建服务文件 `/etc/systemd/system/feishu-story.service`：

```ini
[Unit]
Description=Feishu History Story Bot
After=network.target

[Service]
Type=simple
User=你的用户名
WorkingDirectory=/path/to/feishu-history-story
ExecStart=/usr/bin/python3 main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

启动服务：
```bash
sudo systemctl start feishu-story
sudo systemctl enable feishu-story  # 开机自启
sudo systemctl status feishu-story  # 查看状态
```

### 方案 3：使用 Docker（高级）

```dockerfile
# Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

运行：
```bash
docker build -t feishu-story-bot .
docker run -d --name story-bot feishu-story-bot
```

## ⚙️ 配置说明

### 故事风格 (STORY_STYLE)

- `inspirational`: 励志激励 - 强调人物的坚持和成就
- `educational`: 教育知识 - 注重历史知识和背景
- `entertaining`: 娱乐趣味 - 讲述有趣的历史轶事

### 故事长度 (STORY_LENGTH)

- `short`: 约200字 - 快速阅读
- `medium`: 约400字 - 中等篇幅（推荐）
- `long`: 约600字 - 详细叙述

### 发送时间 (SEND_TIME)

24小时制格式，如：
- `"12:00"` - 中午12点
- `"09:00"` - 早上9点
- `"18:30"` - 下午6点30分

## 🗂️ 项目结构

```
feishu-history-story/
├── main.py               # 主程序（定时任务）
├── story_generator.py    # 故事生成器
├── feishu_sender.py      # 飞书消息发送
├── config.py             # 配置文件
├── requirements.txt      # 依赖列表
└── README.md            # 本文档
```

## 🔧 故障排查

### 1. 故事生成失败
- 检查 Claude API Key 是否正确
- 检查网络连接

### 2. 飞书发送失败
- 确认 Webhook URL 是否正确
- 检查群机器人是否被移除
- 查看飞书群机器人的消息频率限制

### 3. 定时任务不执行
- 确认服务器时区设置
- 查看程序日志
- 确保程序持续运行

## 📝 历史人物库

当前包含 25+ 历史人物，包括：

**中国古代**: 孔子、诸葛亮、屈原、司马迁、李白、苏轼等
**中国近现代**: 郑和、李时珍、曹雪芹等
**世界历史**: 苏格拉底、亚历山大、达芬奇、牛顿、爱因斯坦、居里夫人等

可以在 `story_generator.py` 中的 `historical_figures` 列表中添加更多人物。

## 🎯 未来计划

- [ ] 添加更多历史人物
- [ ] 支持用户自定义人物列表
- [ ] 添加图片生成功能
- [ ] 支持多群发送
- [ ] 记录发送历史，避免重复

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

Made with ❤️ by Aivilo Team
