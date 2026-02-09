# 🚀 5分钟快速部署指南

## 前提条件
- [ ] 已购买云服务器（推荐：阿里云/腾讯云，约¥100/年）
- [ ] 已获得服务器 IP 地址和登录密码
- [ ] 已在 config.py 中配置好飞书 Webhook URL

## 部署步骤

### 1️⃣ 从你的 Mac 上传项目到服务器

打开 Mac 终端，运行：

```bash
cd /Users/lvyiling/Playground
scp -r feishu-history-story root@你的服务器IP:/root/
```

例如：
```bash
scp -r feishu-history-story root@123.45.67.89:/root/
```

输入服务器密码，等待上传完成（约10秒）。

### 2️⃣ 连接到服务器

```bash
ssh root@你的服务器IP
```

### 3️⃣ 一键部署

在服务器上运行：

```bash
cd /root/feishu-history-story
chmod +x deploy.sh
./deploy.sh
```

脚本会自动：
- ✅ 安装 Python 和依赖
- ✅ 测试功能
- ✅ 创建系统服务
- ✅ 启动机器人
- ✅ 设置开机自启

### 4️⃣ 验证部署

```bash
# 查看服务状态
sudo systemctl status feishu-story

# 查看运行日志
tail -f bot.log
```

看到类似输出说明成功：
```
🤖 飞书历史故事机器人启动
⏰ 定时：每天 12:00 发送故事
📅 下次执行时间：2026-02-09 12:00:00
```

## 完成！🎉

你的机器人现在：
- ✅ 每天中午12点自动发送历史故事
- ✅ 24/7 持续运行
- ✅ 服务器重启后自动启动
- ✅ 异常自动恢复

---

## 常用操作

### 查看实时日志
```bash
tail -f /root/feishu-history-story/bot.log
```

### 修改配置
```bash
nano /root/feishu-history-story/config.py
# 修改后保存，重启服务
sudo systemctl restart feishu-story
```

### 停止服务
```bash
sudo systemctl stop feishu-story
```

### 重启服务
```bash
sudo systemctl restart feishu-story
```

---

## 遇到问题？

查看完整部署指南：[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

包含：
- 如何购买云服务器
- 详细的故障排查
- 更多配置选项
- 常见问题解答
