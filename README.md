# Autonomous Cashflow Agent (AI Tự Chủ Kinh Doanh & Tự Nuôi Sống)

Hệ thống AI tự động nghiên cứu cơ hội kinh doanh số bằng tiền pháp định (USD / Stripe / Ngân hàng), tự cấp vốn mồi từ các vé thử nghiệm vi mô, tự sản xuất sản phẩm/dịch vụ, tự thu tiền và phân chia lợi nhuận ròng.

---

## 📌 1. Nguyên lý vận hành cốt lõi

1. **Vốn ban đầu**: Cấp \$100.00 (hoặc số tiền bạn chọn).
2. **Cơ chế vé thử nghiệm ($10/vé)**: Agent chỉ được tiêu tối đa \$10 cho mỗi ý tưởng. Nếu không tạo ra doanh thu trong hạn mức vé, cơ chế ngắt mạch (Circuit Breaker) tự động dừng để bảo toàn vốn.
3. **Vòng tuần hoàn phân bổ lợi nhuận**:
   - **40%**: Chuyển thẳng về tài khoản/thẻ của bạn (Cổ tức cho Chủ).
   - **35%**: Tích lũy vào quỹ nâng cấp phần cứng (Server / GPU / RAM).
   - **25%**: Hoàn lại vốn lưu động để Agent tiếp tục mở rộng các thử nghiệm mới.

---

## 🏗️ 2. Cấu trúc thư mục

```
autonomous-cashflow-agent/
├── config.py             # Cấu hình vốn, vé thử nghiệm, tỷ lệ chia lợi nhuận
├── run.py                # Nhạc trưởng điều phối toàn bộ chu trình tự động
├── core/
│   ├── treasury.py       # Quản lý dòng tiền, cấp vé, kiểm soát cắt lỗ
│   ├── scout.py          # Trinh sát cơ hội nhu cầu cao trên thị trường số
│   ├── evaluator.py      # Hội đồng thẩm định rủi ro & tỷ suất ROI
│   ├── executor.py       # Tự sản xuất sản phẩm (Digital Asset, Micro API, Dataset)
│   └── gateway.py        # Tích hợp Stripe / Cổng thanh toán & theo dõi nâng cấp máy
├── db/
│   └── database.py       # Cơ sở dữ liệu SQLite lưu sổ cái và lịch sử dự án
└── products/             # Nơi lưu trữ các sản phẩm số mà AI tự tạo ra
```

---

## 🚀 3. Cách chạy thử nghiệm

```bash
cd /Users/macbook/.gemini/antigravity/scratch/autonomous-cashflow-agent
python3 run.py
```
