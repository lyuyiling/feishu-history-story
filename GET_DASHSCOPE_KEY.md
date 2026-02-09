# 🔑 如何获取阿里云通义千问 API Key

## 为什么选择通义千问？

- ✅ **国内访问稳定** - 阿里云服务器访问阿里云API无障碍
- ✅ **免费额度充足** - 新用户有免费额度
- ✅ **响应速度快** - 国内网络延迟低
- ✅ **中文理解好** - 专为中文优化

---

## 📝 获取步骤（5分钟）

### 1. 注册/登录阿里云账号

访问：https://www.aliyun.com

- 如果你已经购买了阿里云服务器，应该已经有账号了
- 直接登录即可

### 2. 开通通义千问服务

访问：https://dashscope.console.aliyun.com/

- 首次访问会提示开通服务
- 点击"立即开通"
- **免费开通，无需付费**

### 3. 创建 API Key

开通后，在控制台页面：

1. 找到左侧菜单 → **API-KEY 管理**
2. 或直接访问：https://dashscope.console.aliyun.com/apiKey
3. 点击 **"创建新的API-KEY"**
4. 复制生成的 API Key（类似：`sk-xxxxxxxxxxxxx`）

⚠️ **重要**：API Key 只显示一次，请立即复制保存！

### 4. 配置到项目

编辑 `.env` 文件，填入你的 API Key：

```env
AI_PROVIDER=dashscope
DASHSCOPE_API_KEY=sk-xxxxxxxxxxxxx
```

---

## 💰 费用说明

### 免费额度

新用户开通后，通义千问提供：
- **免费额度**：可供测试和小规模使用
- 具体额度查看：https://help.aliyun.com/document_detail/2712581.html

### 付费模式

免费额度用完后：
- **qwen-turbo**（本项目使用）：约 ¥0.002/1000 tokens
- 每天一条历史故事约 500-800 tokens
- **月成本约 ¥1-3**（极低）

比 Claude 便宜很多，且在国内访问稳定！

---

## 🧪 测试 API Key

### 在本地测试

```bash
cd /Users/lvyiling/Playground/feishu-history-story

# 确保已安装依赖
pip3 install dashscope

# 测试生成故事
python3 story_generator.py
```

如果看到故事生成成功，说明 API Key 配置正确！

### 在服务器测试

```bash
cd /root/feishu-history-story

# 安装依赖
pip3 install dashscope

# 编辑 .env 文件，填入 API Key
nano .env

# 测试
python3 main.py test
```

---

## 📊 模型选择

通义千问提供多个模型，在 `story_generator.py` 中可以切换：

| 模型 | 特点 | 价格 | 推荐场景 |
|------|------|------|---------|
| **qwen-turbo** | 快速、便宜 | ¥0.002/1k tokens | 日常使用（默认） |
| qwen-plus | 更强大 | ¥0.008/1k tokens | 需要更好的文本质量 |
| qwen-max | 最强 | ¥0.04/1k tokens | 专业创作 |

修改位置（`story_generator.py` 第114行）：
```python
response = Generation.call(
    model='qwen-turbo',  # 改为 'qwen-plus' 或 'qwen-max'
    ...
)
```

---

## ❓ 常见问题

### Q1: 提示 "AuthenticationError" 怎么办？
A: API Key 错误或已过期，请重新创建并复制正确的 Key

### Q2: 提示 "流控限制" 怎么办？
A: 调用频率太高，稍等几秒再试，或升级到付费额度

### Q3: 想切回 Claude 怎么办？
A: 编辑 `.env` 文件，改为：
```env
AI_PROVIDER=anthropic
```

### Q4: 可以同时配置两个吗？
A: 可以！两个 API Key 都填上，通过 `AI_PROVIDER` 切换使用

---

## 🔗 相关链接

- 通义千问控制台：https://dashscope.console.aliyun.com/
- API 文档：https://help.aliyun.com/document_detail/2712195.html
- 定价说明：https://help.aliyun.com/document_detail/2712581.html
- Python SDK：https://github.com/aliyun/alibabacloud-python-sdk-dashscope

---

**搞定后记得测试一下！** 🎉
