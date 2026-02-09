# 🔒 安全说明

## 重要提醒

本项目使用 `.env` 文件管理敏感信息，请**务必注意以下安全事项**：

## ✅ 已实施的安全措施

### 1. 环境变量隔离
- ✅ 所有敏感信息（API Key、Webhook URL）存储在 `.env` 文件中
- ✅ `.env` 文件已添加到 `.gitignore`，**不会提交到 Git**
- ✅ 提供 `.env.example` 作为配置模板

### 2. 配置文件结构
```
feishu-history-story/
├── .env                  # ❌ 不提交到 Git（包含真实密钥）
├── .env.example         # ✅ 可以提交（仅模板）
├── .gitignore           # ✅ 忽略 .env 文件
└── config.py            # ✅ 从环境变量读取配置
```

## 🚨 请务必遵守

### ❌ 绝对不要做的事
1. **不要**直接在代码中写入 API Key 或 Webhook URL
2. **不要**将 `.env` 文件提交到 Git
3. **不要**在公开场合分享 `.env` 文件内容
4. **不要**将 `.env` 文件上传到云存储或发送给他人

### ✅ 应该做的事
1. **使用** `.env.example` 作为模板，本地创建 `.env`
2. **确保** `.env` 在 `.gitignore` 中
3. **定期**更换 API Key 和 Webhook URL
4. **使用**环境变量或密钥管理服务（如 AWS Secrets Manager）

## 📝 部署到服务器时

### 方法 1：手动创建 .env（推荐）

在服务器上手动创建 `.env` 文件：

```bash
cd /root/feishu-history-story
nano .env
```

粘贴内容：
```env
CLAUDE_API_KEY=你的实际key
FEISHU_WEBHOOK_URL=你的实际webhook
```

保存后设置权限：
```bash
chmod 600 .env  # 只有所有者可读写
```

### 方法 2：使用安全传输

如果必须从本地传输 `.env` 到服务器：

```bash
# 使用 scp（加密传输）
scp .env root@服务器IP:/root/feishu-history-story/

# 传输后立即设置权限
ssh root@服务器IP "chmod 600 /root/feishu-history-story/.env"
```

## 🔍 检查清单

在提交代码前，请确认：

- [ ] `.env` 文件在 `.gitignore` 中
- [ ] 代码中没有硬编码的密钥
- [ ] 运行 `git status` 确认 `.env` 未被追踪
- [ ] `.env.example` 只包含示例值，不含真实密钥

## 🛡️ 密钥泄露应对

如果不小心泄露了密钥：

### 1. 立即撤销
- **Claude API Key**: 访问 Anthropic 控制台，撤销并重新生成
- **飞书 Webhook**: 在飞书群机器人设置中重置 Webhook

### 2. 从 Git 历史中移除

如果已经提交到 Git：

```bash
# 使用 git filter-branch 或 BFG Repo-Cleaner
# 这是高级操作，请谨慎使用

# 或者简单但不彻底的方法：
git rm --cached .env
git commit -m "Remove sensitive file"
git push --force
```

**注意**：即使删除，Git 历史中仍可能存在，最安全的做法是**撤销密钥**。

## 📚 参考资源

- [GitHub Security Best Practices](https://docs.github.com/en/code-security)
- [OWASP API Security](https://owasp.org/www-project-api-security/)
- [12-Factor App: Config](https://12factor.net/config)

---

**记住**：密钥就像你家的钥匙，不要随便给别人，也不要到处乱放！🔑
