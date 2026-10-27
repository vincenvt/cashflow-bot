#!/bin/bash
# ==============================================================================
# SCRIPT CÀI ĐẶT TỰ ĐỘNG CHẠY 24/7 TRÊN CLOUD VPS (UBUNTU / DEBIAN)
# ==============================================================================
set -e

echo "=========================================================="
echo "🚀 ĐANG CÀI ĐẶT 'BOT KIẾM TIỀN' CHẠY 24/7 TRÊN CLOUD VPS"
echo "=========================================================="

# 1. Cập nhật hệ thống và cài đặt gói phụ thuộc
echo "📦 1. Đang cài đặt Python3, pip và ffmpeg..."
sudo apt-get update -y
sudo apt-get install -y python3 python3-pip ffmpeg curl

# 2. Cài đặt các thư viện Python
echo "🐍 2. Cài đặt thư viện Python..."
pip3 install -r requirements.txt || pip install -r requirements.txt

# 3. Tạo systemd service để chạy ngầm vĩnh viễn 24/7
echo "⚙️ 3. Thiết lập dịch vụ Systemd tự khởi động cùng máy chủ..."
APP_DIR=$(pwd)
CURRENT_USER=$(whoami)

sudo tee /etc/systemd/system/bot-kiem-tien.service > /dev/null <<EOF
[Unit]
Description=Bot Kiem Tien Autonomous Cashflow 24/7
After=network.target

[Service]
Type=simple
User=${CURRENT_USER}
WorkingDirectory=${APP_DIR}
ExecStart=/usr/bin/python3 ${APP_DIR}/app.py
Restart=always
RestartSec=5
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

# 4. Kích hoạt và bật service
echo "🚀 4. Kích hoạt dịch vụ 24/7..."
sudo systemctl daemon-reload
sudo systemctl enable bot-kiem-tien.service
sudo systemctl restart bot-kiem-tien.service

SERVER_IP=$(curl -s https://api.ipify.org || hostname -I | awk '{print $1}')

echo "=========================================================="
echo "🎉 CHÚC MỪNG! HỆ THỐNG ĐÃ CHẠY 24/7 THÀNH CÔNG!"
echo "=========================================================="
echo "👉 Truy cập Dashboard từ điện thoại hoặc máy tính tại:"
echo "   http://${SERVER_IP}:8888"
echo ""
echo "💡 Các lệnh hữu ích:"
echo "   • Xem nhật ký chạy: sudo journalctl -u bot-kiem-tien.service -f"
echo "   • Khởi động lại bot: sudo systemctl restart bot-kiem-tien.service"
echo "   • Dừng bot: sudo systemctl stop bot-kiem-tien.service"
echo "=========================================================="
