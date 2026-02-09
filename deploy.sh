#!/bin/bash
# 飞书历史故事机器人 - 一键部署脚本

set -e  # 遇到错误立即停止

echo "=========================================="
echo "🚀 飞书历史故事机器人 - 自动部署脚本"
echo "=========================================="
echo ""

# 检查是否在正确的目录
if [ ! -f "main.py" ]; then
    echo "❌ 错误：请在项目根目录运行此脚本"
    echo "当前目录：$(pwd)"
    exit 1
fi

# 检查操作系统
if [ -f /etc/os-release ]; then
    . /etc/os-release
    OS=$ID
    echo "📋 检测到操作系统：$PRETTY_NAME"
else
    echo "⚠️  无法检测操作系统，假设为 Ubuntu/Debian"
    OS="ubuntu"
fi

echo ""
echo "步骤 1/5: 更新系统包..."
echo "=========================================="
if [ "$OS" = "ubuntu" ] || [ "$OS" = "debian" ]; then
    sudo apt update -y
elif [ "$OS" = "centos" ] || [ "$OS" = "rhel" ]; then
    sudo yum update -y
fi

echo ""
echo "步骤 2/5: 安装 Python 3 和 pip..."
echo "=========================================="
if ! command -v python3 &> /dev/null; then
    if [ "$OS" = "ubuntu" ] || [ "$OS" = "debian" ]; then
        sudo apt install -y python3 python3-pip
    elif [ "$OS" = "centos" ] || [ "$OS" = "rhel" ]; then
        sudo yum install -y python3 python3-pip
    fi
else
    echo "✅ Python 3 已安装"
fi

python3 --version
pip3 --version

echo ""
echo "步骤 3/5: 安装 Python 依赖包..."
echo "=========================================="
pip3 install -r requirements.txt

echo ""
echo "步骤 4/5: 测试运行..."
echo "=========================================="
echo "正在测试故事生成和飞书发送功能..."
python3 main.py test

if [ $? -eq 0 ]; then
    echo "✅ 测试成功！"
else
    echo "❌ 测试失败，请检查配置"
    exit 1
fi

echo ""
echo "步骤 5/5: 创建 systemd 服务..."
echo "=========================================="

# 获取当前目录的绝对路径
CURRENT_DIR=$(pwd)
PYTHON_PATH=$(which python3)

# 创建 systemd 服务文件
sudo tee /etc/systemd/system/feishu-story.service > /dev/null <<EOF
[Unit]
Description=Feishu History Story Bot
After=network.target

[Service]
Type=simple
User=$(whoami)
WorkingDirectory=$CURRENT_DIR
ExecStart=$PYTHON_PATH main.py
Restart=always
RestartSec=10
StandardOutput=append:$CURRENT_DIR/bot.log
StandardError=append:$CURRENT_DIR/bot.log

[Install]
WantedBy=multi-user.target
EOF

# 重新加载 systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start feishu-story

# 设置开机自启
sudo systemctl enable feishu-story

# 等待 2 秒让服务启动
sleep 2

# 检查服务状态
if sudo systemctl is-active --quiet feishu-story; then
    echo "✅ 服务启动成功！"
else
    echo "⚠️  服务可能未正常启动，请检查日志"
fi

echo ""
echo "=========================================="
echo "🎉 部署完成！"
echo "=========================================="
echo ""
echo "📊 服务信息："
echo "  - 服务名称：feishu-story"
echo "  - 工作目录：$CURRENT_DIR"
echo "  - 日志文件：$CURRENT_DIR/bot.log"
echo "  - Python 路径：$PYTHON_PATH"
echo ""
echo "📝 常用命令："
echo "  查看状态：sudo systemctl status feishu-story"
echo "  停止服务：sudo systemctl stop feishu-story"
echo "  启动服务：sudo systemctl start feishu-story"
echo "  重启服务：sudo systemctl restart feishu-story"
echo "  查看日志：tail -f $CURRENT_DIR/bot.log"
echo "  实时日志：journalctl -u feishu-story -f"
echo ""
echo "🔔 下次执行时间："
sudo systemctl status feishu-story | grep "Active:"
echo ""
echo "✨ 你的历史故事机器人现在已经 24/7 运行了！"
echo ""
