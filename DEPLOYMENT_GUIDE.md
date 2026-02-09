# 🚀 云服务器部署完整指南

## 📋 目录
1. [购买云服务器](#1-购买云服务器)
2. [连接到服务器](#2-连接到服务器)
3. [部署项目](#3-部署项目)
4. [启动和管理](#4-启动和管理)
5. [常见问题](#5-常见问题)

---

## 1. 购买云服务器

### 推荐的云服务提供商

#### 🇨🇳 国内服务商（推荐）

**阿里云 ECS**
- 新用户优惠：约 ¥99/年
- 网址：https://www.aliyun.com/product/ecs

**腾讯云 CVM**
- 新用户优惠：约 ¥95/年
- 网址：https://cloud.tencent.com/product/cvm

**华为云 ECS**
- 新用户优惠：约 ¥89/年
- 网址：https://www.huaweicloud.com/product/ecs.html

#### 🌍 国际服务商

**AWS Lightsail**
- 最低配置：约 $3.5/月（¥25/月）
- 网址：https://aws.amazon.com/lightsail/

**DigitalOcean**
- 最低配置：$4/月（¥28/月）
- 网址：https://www.digitalocean.com/

---

### 最低配置要求

本项目非常轻量，最低配置即可：

```
CPU:      1核
内存:     512MB（1GB 更佳）
硬盘:     10GB
带宽:     1Mbps
操作系统:  Ubuntu 20.04/22.04 或 CentOS 7/8
```

**预算参考**：
- 国内云：约 ¥100/年（新用户优惠）
- 国际云：约 ¥25-50/月

---

### 购买步骤（以阿里云为例）

1. **注册账号**
   - 访问 https://www.aliyun.com
   - 注册账号（需要实名认证）

2. **选择云服务器 ECS**
   - 进入产品 → 云服务器 ECS
   - 选择"新人专享"或"轻量应用服务器"

3. **配置选择**
   - **地域**：选择离你最近的地区（如华东2-上海）
   - **实例规格**：1核1GB 或 1核2GB
   - **镜像**：Ubuntu 22.04 64位（推荐）
   - **存储**：系统盘 20GB 足够
   - **网络**：按使用流量计费（1Mbps）
   - **安全组**：开放 22 端口（SSH）

4. **设置密码**
   - 记住你的服务器登录密码
   - 建议使用强密码（包含大小写字母、数字、符号）

5. **购买时长**
   - 建议先买 1 个月试用
   - 确认没问题后再续费 1 年（更优惠）

6. **完成购买**
   - 支付后等待 2-5 分钟
   - 在控制台可以看到你的服务器 IP 地址

---

## 2. 连接到服务器

### 方法 1：使用 macOS/Linux 终端（推荐）

打开终端，输入：

```bash
ssh root@你的服务器IP
```

例如：
```bash
ssh root@123.45.67.89
```

首次连接会提示：
```
Are you sure you want to continue connecting (yes/no)?
```
输入 `yes` 并回车，然后输入购买时设置的密码。

### 方法 2：使用云服务商的网页终端

在云服务商控制台，找到你的服务器：
- 阿里云：点击"远程连接" → "VNC"
- 腾讯云：点击"登录" → "标准登录"
- AWS：使用 AWS Console 的 SSH 连接

---

## 3. 部署项目

连接到服务器后，按以下步骤操作：

### 步骤 1：安装 Python 和依赖

```bash
# 更新系统包
sudo apt update

# 安装 Python 3 和 pip
sudo apt install -y python3 python3-pip

# 验证安装
python3 --version
pip3 --version
```

### 步骤 2：上传项目文件

**方案 A：使用 scp 命令（从你的 Mac 上传）**

在你的 Mac 终端（不是服务器）运行：

```bash
cd /Users/lvyiling/Playground
scp -r feishu-history-story root@你的服务器IP:/root/
```

例如：
```bash
scp -r feishu-history-story root@123.45.67.89:/root/
```

输入服务器密码后，所有文件会自动上传。

**方案 B：使用 Git（如果你有 GitHub 仓库）**

在服务器上运行：
```bash
cd /root
git clone https://github.com/你的用户名/feishu-history-story.git
cd feishu-history-story
```

**方案 C：手动创建文件（适合文件少的情况）**

在服务器上：
```bash
mkdir -p /root/feishu-history-story
cd /root/feishu-history-story

# 创建各个文件
nano config.py
# 复制粘贴 config.py 的内容，Ctrl+X 保存

nano story_generator.py
# 复制粘贴内容...

# 依此类推
```

### 步骤 3：安装 Python 依赖

```bash
cd /root/feishu-history-story
pip3 install -r requirements.txt
```

### 步骤 4：测试运行

```bash
# 测试生成故事
python3 story_generator.py

# 测试完整流程
python3 main.py test
```

如果看到"消息发送成功"，说明一切正常！

---

## 4. 启动和管理

### 方法 1：使用 nohup（简单快速）

```bash
# 启动程序（后台运行）
cd /root/feishu-history-story
nohup python3 -u main.py > bot.log 2>&1 &

# 查看运行状态
tail -f bot.log

# 查看进程
ps aux | grep "python3 main.py"

# 停止程序
pkill -f "python3 main.py"
```

### 方法 2：使用 systemd（推荐，更稳定）

创建系统服务：

```bash
# 创建服务文件
sudo nano /etc/systemd/system/feishu-story.service
```

粘贴以下内容：

```ini
[Unit]
Description=Feishu History Story Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/feishu-history-story
ExecStart=/usr/bin/python3 main.py
Restart=always
RestartSec=10
StandardOutput=append:/root/feishu-history-story/bot.log
StandardError=append:/root/feishu-history-story/bot.log

[Install]
WantedBy=multi-user.target
```

保存后（Ctrl+X, Y, Enter），运行：

```bash
# 重新加载 systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start feishu-story

# 设置开机自启
sudo systemctl enable feishu-story

# 查看状态
sudo systemctl status feishu-story

# 查看日志
tail -f /root/feishu-history-story/bot.log
```

**常用命令**：
```bash
# 停止服务
sudo systemctl stop feishu-story

# 重启服务
sudo systemctl restart feishu-story

# 查看实时日志
journalctl -u feishu-story -f
```

---

## 5. 常见问题

### Q1: 如何修改配置？

```bash
# SSH 连接到服务器
ssh root@你的服务器IP

# 编辑配置
cd /root/feishu-history-story
nano config.py

# 修改后保存，重启服务
sudo systemctl restart feishu-story
```

### Q2: 如何查看历史日志？

```bash
cd /root/feishu-history-story
cat bot.log          # 查看全部
tail -100 bot.log    # 查看最后 100 行
grep "成功" bot.log   # 搜索关键词
```

### Q3: 程序崩溃了怎么办？

如果使用了 systemd 服务，会自动重启。查看日志：
```bash
sudo systemctl status feishu-story
journalctl -u feishu-story -n 50
```

### Q4: 如何更新代码？

```bash
# 方法 1：从本地重新上传
scp -r /Users/lvyiling/Playground/feishu-history-story root@服务器IP:/root/

# 方法 2：Git 拉取（如果用了 Git）
cd /root/feishu-history-story
git pull

# 重启服务
sudo systemctl restart feishu-story
```

### Q5: 如何确认程序在运行？

```bash
# 检查进程
ps aux | grep python3

# 检查服务状态（如果用了 systemd）
sudo systemctl status feishu-story

# 查看最新日志
tail -20 /root/feishu-history-story/bot.log
```

### Q6: 如何更改发送时间？

```bash
# 编辑配置
nano /root/feishu-history-story/config.py

# 修改 SEND_TIME（如改成早上 9 点）
SEND_TIME = "09:00"

# 保存后重启
sudo systemctl restart feishu-story
```

### Q7: 服务器到期后怎么办？

- 提前续费（云服务商会提醒）
- 或者将数据备份到新服务器
- bot.log 和配置文件记得保存

---

## 🎯 快速部署脚本

如果你想一键部署，可以使用下面的脚本：

```bash
#!/bin/bash
# 保存为 deploy.sh

echo "🚀 开始部署飞书历史故事机器人..."

# 1. 安装依赖
sudo apt update
sudo apt install -y python3 python3-pip

# 2. 安装 Python 包
cd /root/feishu-history-story
pip3 install -r requirements.txt

# 3. 测试运行
python3 main.py test

# 4. 创建 systemd 服务
sudo tee /etc/systemd/system/feishu-story.service > /dev/null <<EOF
[Unit]
Description=Feishu History Story Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/feishu-history-story
ExecStart=/usr/bin/python3 main.py
Restart=always
RestartSec=10
StandardOutput=append:/root/feishu-history-story/bot.log
StandardError=append:/root/feishu-history-story/bot.log

[Install]
WantedBy=multi-user.target
EOF

# 5. 启动服务
sudo systemctl daemon-reload
sudo systemctl start feishu-story
sudo systemctl enable feishu-story

echo "✅ 部署完成！"
echo "查看状态: sudo systemctl status feishu-story"
echo "查看日志: tail -f /root/feishu-history-story/bot.log"
```

**使用方法**：
1. 先上传项目文件到服务器
2. 创建脚本：`nano deploy.sh`
3. 粘贴上面的内容，保存
4. 添加执行权限：`chmod +x deploy.sh`
5. 运行：`./deploy.sh`

---

## 📞 需要帮助？

如果在部署过程中遇到问题：
1. 检查错误日志
2. 确认网络连接
3. 验证配置文件格式
4. 查看本文档的常见问题部分

---

**部署完成后，你的机器人将：**
- ✅ 每天中午12点自动发送历史故事到飞书
- ✅ 24/7 持续运行
- ✅ 服务器重启后自动启动
- ✅ 出错自动恢复

祝部署顺利！🎉
