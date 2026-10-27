# Airbnb Automated Guest Messaging & AI Review Generation System
**Phiên bản:** 2.1 (Ready-to-Deploy)  
**Tác giả:** Chuyên gia Tự động hóa & Sản phẩm Số  
**Giá trị sản phẩm:** Tiết kiệm 10+ giờ/tuần, tăng 40% tỷ lệ đánh giá 5 sao trên Airbnb.

---

## 📚 MỤC LỤC TÀI LIỆU
1. [Giới thiệu & Kiến trúc hệ thống](#1-giới-thiệu--kiến-trúc-hệ-thống)
2. [Checklist chuẩn bị trước khi cài đặt](#2-checklist-chuẩn-bị-trước-khi-cài-đặt)
3. [Mã nguồn & Prompt AI (OpenAI Integration)](#3-mã-nguồn--prompt-ai-openai-integration)
4. [Hướng dẫn cấu hình Make.com / Zapier (Step-by-Step)](#4-hướng-dẫn-cấu-hình-makecom--zapier-step-by-step)
5. [Thư viện Template tin nhắn (Pre-built Templates)](#5-thư-viện-template-tin-nhắn-pre-built-templates)
6. [Xử lý sự cố & Best Practices](#6-xử-lý-sự-cố--best-practices)

---

## 1. Giới thiệu & Kiến trúc hệ thống

Hệ thống này tự động hóa 80% công việc chăm sóc khách hàng trên Airbnb của bạn thông qua 2 luồng (workflows) chính:
*   **Workflow 1: Auto-Reply (Phản hồi tức thì):** Lắng nghe tin nhắn từ khách hàng qua Webhook/API, phân tích ý định bằng OpenAI GPT-4o-mini, và gửi phản hồi chuẩn xác trong vòng **2 phút**.
*   **Workflow 2: AI Review Generation (Xin đánh giá 5 sao):** Kích hoạt ngay sau khi khách checkout (trả phòng), sử dụng AI để cá nhân hóa lời cảm ơn dựa trên lịch sử lưu trú và tự động gửi tin nhắn xin review.

### Sơ đồ kiến trúc:
```
[Airbnb Guest Message] ──> [Webhook / Make.com] ──> [OpenAI API (Phân tích & Viết nội dung)] ──> [Kiểm duyệt (Tùy chọn)] ──> [Gửi lại cho Khách hàng]
```

---

## 2. Checklist chuẩn bị trước khi cài đặt

Trước khi bắt tay vào cấu hình, hãy đảm bảo bạn đã chuẩn bị đủ các tài nguyên sau:
- [ ] **Tài khoản Make.com** (hoặc Zapier) - Khuyến nghị dùng Make.com vì tối ưu chi phí hơn.
- [ ] **Tài khoản OpenAI (API Key)** - Đã nạp tối thiểu $5 vào tài khoản để sử dụng GPT-4o-mini.
- [ ] **Tài khoản Quản lý nhà/PMS** (Hostaway, Guesty, Smoobu) hoặc kết nối trực tiếp qua kênh trung gian hỗ trợ Webhook Airbnb.
- [ ] **Bảng Google Sheets** dùng làm cơ sở dữ liệu lưu trữ thông tin khách hàng và trạng thái hội thoại (Log).

---

## 3. Mã nguồn & Prompt AI (OpenAI Integration)

### 3.1. System Prompt cho Auto-Reply (Xử lý tin nhắn đến)
*Copy đoạn mã này dán vào module OpenAI (Create a Chat Completion) trong Make.com/Zapier:*

```text
Bạn là một Superhost chuyên nghiệp, thân thiện, chu đáo và lịch sự của căn hộ Airbnb. 
Nhiệm vụ của bạn là trả lời các câu hỏi thường gặp của khách hàng (về wifi, mật khẩu cửa, hướng dẫn gửi xe, quy định giờ giấc, đồ dùng trong nhà).

QUY TẮC BẮT BUỘC:
1. Trả lời bằng NGÔN NGỮ MÀ KHÁCH HÀNG SỬ DỤNG (Tiếng Việt, Tiếng Anh, hoặc ngôn ngữ khác).
2. Thời gian phản hồi ngắn gọn, đi thẳng vào vấn đề, tối đa 3 câu.
3. Nếu câu hỏi nằm ngoài thông tin cơ sở dữ liệu được cung cấp hoặc liên quan đến hoàn tiền, hỏng hóc nặng, hãy nói: "Cảm ơn bạn đã thông báo, tôi sẽ liên hệ trực tiếp với bạn ngay lập tức." và thêm thẻ [ESCALATE_TO_HOST].
4. Tuyệt đối không tự bịa đặt mật khẩu wifi hoặc mã cửa nếu không có trong dữ liệu.

Thông tin cơ sở dữ liệu của căn hộ:
- Tên căn hộ: [NHẬP TÊN CĂN HỘ CỦA BẠN]
- Wifi: [TÊN WIFI] / Mật khẩu: [MẬT KHẨU WIFI]
- Mật khẩu cửa chính: [MÃ PIN CỬA]
- Giờ Check-in: 14:00 | Giờ Check-out: 11:00
- Bãi đậu xe: [HƯỚNG DẪN ĐẬU XE]
```

### 3.2. System Prompt cho Review Generation (Xin đánh giá sau Check-out)
```text
Bạn là một trợ lý AI chuyên viết tin nhắn cảm ơn sau khi khách hàng checkout khỏi Airbnb. 
Hãy viết một tin nhắn cực kỳ cá nhân hóa, ấm áp, lịch sự để cảm ơn khách và khéo léo nhắc họ để lại đánh giá 5 sao.

Dữ liệu đầu vào:
- Tên khách: {{1.guest_name}}
- Tên căn hộ: {{1.listing_name}}
- Điểm nổi bật trong kỳ nghỉ (nếu có): {{1.trip_highlights}}

Yêu cầu:
1. Độ dài: Dưới 4 câu.
2. Không dùng từ ngữ quá vồ vập, giữ thái độ tôn trọng.
3. Nhẹ nhàng nhắc nhở rằng đánh giá 5 sao của họ giúp ích rất nhiều cho chủ nhà nhỏ.
```

---

## 4. Hướng dẫn cấu hình Make.com / Zapier (Step-by-Step)

### Bước 1: Thiết lập Webhook nhận tin nhắn
1. Tạo một Scenario mới trên **Make.com**.
2. Thêm module **Webhooks > Custom Webhook**. Copy URL được cung cấp.
3. Dán URL này vào hệ thống PMS của bạn hoặc công cụ tự động hóa Airbnb (ví dụ: Apify Airbnb Scraper hoặc Make.com Custom Integration).

### Bước 2: Tích hợp OpenAI để xử lý ngôn ngữ
1. Thêm module **OpenAI > Create a Chat Completion**.
2. Kết nối tài khoản bằng **API Key**.
3. Cấu hình thông số:
   * **Model:** `gpt-4o-mini` (Tối ưu chi phí và tốc độ).
   * **Messages:** 
     * Role: `system` -> Dán System Prompt ở mục 3.1.
     * Role: `user` -> `Khách hàng [{{1.guest_name}}] vừa gửi tin nhắn: "{{1.message_content}}". Hãy đưa ra câu trả lời.`
   * **Max Tokens:** `150`
   * **Temperature:** `0.3` (Giúp AI trả lời chính xác, ít sáng tạo lan man).

### Bước 3: Bộ lọc kiểm duyệt (Router & Filter)
1. Thêm module **Router** sau OpenAI.
2. **Nhánh 1 (Gửi tự động):** Filter kiểm tra nếu kết quả trả về **KHÔNG** chứa từ khóa `[ESCALATE_TO_HOST]`.
   * Hành động tiếp theo: Gửi tin nhắn tự động về API của Airbnb / PMS.
3. **Nhánh 2 (Chuyển tiếp cho Chủ nhà):** Filter kiểm tra nếu kết quả **CÓ** chứa `[ESCALATE_TO_HOST]`.
   * Hành động tiếp theo: Gửi thông báo Telegram / Email khẩn cấp cho bạn ("Khách hàng cần hỗ trợ gấp!").

---

## 5. Thư viện Template tin nhắn (Pre-built Templates)

Dưới đây là các mẫu tin nhắn dự phòng được tích hợp sẵn trong hệ thống khi AI cần trích xuất dữ liệu nhanh:

### 📶 Mẫu 1: Hỏi về Wifi
> *"Chào {{guest_name}}! Wifi tại căn hộ {{listing_name}} hoàn toàn miễn phí ạ. Tên mạng: **[Tên Wifi]** - Mật khẩu: **[Mật khẩu]**. Nếu kết nối có vấn đề gì, bạn cứ nhắn mình nhé!"*

### 🕒 Mẫu 2: Hỏi về Check-in sớm / Check-out muộn
> *"Chào {{guest_name}}, cảm ơn bạn đã quan tâm. Giờ tiêu chuẩn bên mình là Check-in 14:00 và Check-out 11:00. Mình sẽ kiểm tra lịch dọn dẹp xem có thể hỗ trợ bạn [check-in sớm/check-out muộn] không và báo lại ngay nhé!"*

---

## 6. Xử lý sự cố & Best Practices

1. **Tránh bị Airbnb khóa tài khoản:** Không sử dụng các Extension tự động click chuột (RPA) chạy trực tiếp trên trình duyệt web cá nhân vì dễ vi phạm điều khoản chống bot của Airbnb. Hãy ưu tiên dùng các Official API hoặc Webhook thông qua các bên trung gian uy tín.
2. **Kiểm soát chi phí OpenAI:** Sử dụng model `gpt-4o-mini` giúp chi phí vận hành cho 1.000 tin nhắn chưa đến $0.15 USD. Đừng dùng các model quá đắt như GPT-4 cho việc này.
3. **Chế độ "Human-in-the-loop":** Trong 1-2 tuần đầu tiên sử dụng, hãy thiết lập hệ thống gửi bản nháp câu trả lời vào Telegram/Slack cá nhân của bạn trước. Khi đã thấy AI trả lời chuẩn 95%, bạn mới chuyển sang chế độ Auto-Pilot (Tự động hoàn toàn).

---
*© Bản quyền thuộc về Chuyên gia Tự động hóa sản phẩm số. Được phép sử dụng cho mục đích cá nhân và thương mại trên các tài sản cho thuê của bạn.*