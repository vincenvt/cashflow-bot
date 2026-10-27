# B2B AI Outreach & Cold Email Prompt Kit for SaaS Founders
**Version:** 2.4 | **Giá niêm yết:** $14.99 USD | **Định dạng:** Digital Bundle (Markdown, JSON, Code Snippets)

---

## 📌 HƯỚNG DẪN SỬ DỤNG NHANH (QUICK START)
Bundle này được thiết kế để áp dụng ngay lập tức cho các quy trình Outbound B2B. Bạn có thể:
1. Sao chép trực tiếp các **AI Prompts** vào ChatGPT (GPT-4o), Claude 3.5 Sonnet, hoặc các công cụ enrichment như Clay.com.
2. Nạp trực tiếp các **Cold Email Sequences** vào Instantly.ai, Smartlead.ai, hoặc Lemlist.
3. Triển khai **Workflow Tự động hóa** qua Make.com / Zapier để cá nhân hóa email tự động quy mô lớn.

---

# PHẦN 1: TỐI ƯU HÓA HẠ TẦNG KỸ THUẬT (TECHNICAL DELIVERABILITY)

Trước khi gửi bất kỳ email nào, hạ tầng của bạn phải đảm bảo email đi thẳng vào **Inbox**, không rơi vào **Spam/Promotions**.

### 1.1. Cấu hình DNS Chuẩn Chỉnh

Thêm các bản ghi DNS sau vào Domain Registrar của bạn (Cloudflare, Namecheap, GoDaddy):

```txt
# 1. SPF Record (Ví dụ với Google Workspace)
Type: TXT
Host: @
Value: v=spf1 include:_spf.google.com ~all

# 2. DKIM Record (Tạo từ Google Admin / Microsoft 365 Admin)
Type: TXT
Host: google._domainkey
Value: v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQE...

# 3. DMARC Record (Bắt buộc cho năm 2024+)
Type: TXT
Host: _dmarc
Value: v=DMARC1; p=none; rua=mailto:dmarc-reports@yourdomain.com; pct=100
```

### 1.2. Quy trình Warm-up Email Bắt Buộc
- **Tuần 1:** Bật Warm-up tự động (Instantly/Smartlead), thiết lập 5 email/ngày, tăng 2 email/ngày.
- **Tuần 2:** Giới hạn 20-25 email warmup/ngày.
- **Tuần 3:** Bắt đầu gửi email thật: 5 email/ngày + Warmup song song.
- **Tuần 4 trở đi:** Tối đa **30-35 outbound emails/ngày/inbox**. (Nên dùng nhiều domain phụ/inbox phụ nếu muốn scale).

---

# PHẦN 2: BỘ PROMPT ENGINE B2B OUTREACH (50+ MẪU LỰA CHỌN)

Dưới đây là bộ prompt tối ưu hóa cao cho **Claude 3.5 Sonnet** và **GPT-4o**. Copy chính xác phần trong khung code.

---

### MÔ-ĐUN A: NGHIÊN CỨU KHÁCH HÀNG MỤC TIÊU (ACCOUNT RESEARCH)

#### Prompt 1: Phân tích bài đăng LinkedIn của ICP để tìm Pain Point
```markdown
[SYSTEM ROLE]: Bạn là một B2B SaaS Account Research Specialist xuất sắc.

[CONTEXT]: Tôi đang bán giải pháp SaaS có tên: {SaaS_Name}. 
Giải pháp này giúp: {Value_Proposition}.

[INPUT DATA]:
Dưới đây là bài đăng gần đây của Target Prospect ({Prospect_Name}, {Job_Title} tại {Company_Name}):
"""
{LinkedIn_Post_Text}
"""

[TASK]:
1. Xác định 1 vấn đề ưu tiên (Priority Pain Point) hoặc mối quan tâm cốt lõi được thể hiện trong bài viết.
2. Kết nối vấn đề đó với giải pháp của chúng tôi một cách tự nhiên.
3. Tạo 1 dòng mở đầu (Icebreaker Line) dài tối đa 25 từ, giọng văn giản dị, giữa 2 người đồng nghiệp, không nịnh hót.

[OUTPUT FORMAT (JSON ONLY)]:
{
  "identified_pain_point": "...",
  "connection_angle": "...",
  "icebreaker_line": "..."
}
```

#### Prompt 2: Trích xuất tín hiệu tuyển dụng (Hiring Signal Analysis)
```markdown
[SYSTEM ROLE]: Bạn là B2B Sales Development Representative (SDR).

[INPUT]: 
Nội dung thông báo tuyển dụng của công ty {Company_Name}:
"""
{Job_Description_Text}
"""

[TASK]:
Dựa vào bài đăng tuyển dụng trên, hãy trích xuất:
1. Công cụ/Tech Stack hiện tại họ đang dùng (nếu có đề cập).
2. Thách thức mà vị trí này cần giải quyết.
3. Viết một đoạn email ngắn (2 câu) theo cấu trúc: "Tôi thấy bạn đang tuyển vị trí [Job_Title] để giải quyết [Thách thức]. Thường khi scale việc này, các team sẽ gặp vướng mắc ở [Pain point mà SaaS của bạn giải quyết]."

[RULES]: Khô g dùng từ sáo rỗng (buzzwords) như "revolutionary", "game-changer", "seamlessly". Giọng văn thẳng thắn, B2B chuyên nghiệp.
```

#### Prompt 3: Tóm tắt sự kiện gọi vốn/Tin tức (Funding News Personalization)
```markdown
[SYSTEM ROLE]: B2B Cold Email Copywriter.

[INPUT]:
Tin tức công ty: {Company_Name} vừa gọi vốn được {Funding_Amount} vòng {Funding_Round}.
Mục tiêu gọi vốn của họ: {Funding_Goal}.

[TASK]:
Viết 2 lựa chọn cho câu mở đầu email outreach:
- Option 1 (Direct Focus): Tập trung vào áp lực phải tăng trưởng sau khi nhận vốn.
- Option 2 (Resource Focus): Tập trung vào việc xây dựng hệ thống/quy trình mới để đáp ứng quy mô mới.

[CONSTRAINT]: Độ dài mỗi option dưới 20 từ. Không chúc mừng suông ("Congrats on the round" -> Quá cũ kỹ).
```

---

### MÔ-ĐUN B: TẠO EMAIL BÁN HÀNG CÁ NHÂN HÓA (FIRST TOUCH GENERATORS)

#### Prompt 4: Khung Framework PAS (Pain - Agitate - Solve)
```markdown
[SYSTEM ROLE]: Bạn là Cold Email Specialist hàng đầu thế giới.

[TARGET PERSONA]:
- Vị trí: {Prospect_Title} (Ví dụ: VP of Sales, Head of Engineering)
- Ngành: {Industry}
- Công ty: {Company_Name}

[OUR SAAS PRODUCT]:
- Tên: {SaaS_Name}
- Vấn đề giải quyết: {Core_Problem}
- Kết quả kiểm chứng (Case Study): {Metric_Result} (Ví dụ: Tăng 35% MMR trong 60 ngày cho Company X)

[TASK]:
Viết một email tiếp cận đầu tiên sử dụng công thức PAS theo tiêu chuẩn:
- Mức độ đọc: Lớp 5 (Simple English/Vietnamese).
- Độ dài: Dưới 80 từ.
- Không chào hỏi rườm rà.
- CTA nhẹ nhàng (Soft CTA) hỏi về sự quan tâm chứ không book lịch ngay.

[OUTPUT TEMPLATE]:
Subject: {Short_Subject}

Hi {First_Name},

[Pain - Nêu vấn đề thực tế họ đang gặp]

[Agitate - Tác động xấu nếu không xử lý vấn đề này]

[Solve - Cách SaaS của chúng tôi xử lý + Proof ngắn gọn]

[Soft CTA - Ví dụ: "Bạn có muốn xem demo 2 phút qua Loom không?"]
```

#### Prompt 5: Khung Framework Trigger-Event Based
```markdown
[SYSTEM ROLE]: B2B Sales Copywriter.

[INPUT VARIABLES]:
- Prospect: {First_Name}, {Title} tại {Company_Name}
- Trigger Event: {Trigger_Event} (VD: Vừa tích hợp Salesforce, mở rộng sang thị trường SEA, ra mắt tính năng X)
- SaaS Value Prop: {Value_Prop}

[TASK]: Viết 1 email tiếp cận ngắn dựa trên Trigger Event trên.

[REQUIREMENTS]:
- Subject Line: Tối đa 4 từ, viết thường toàn bộ (lowercase), ví dụ: "question re: {Trigger_Event_Short}"
- Dòng 1: Đề cập trực tiếp tới Trigger Event.
- Dòng 2: Nêu sự thật đau đớn mà 80% công ty gặp phải khi thực hiện Trigger Event đó.
- Dòng 3: Giải pháp ngắn gọn.
- Dòng 4: Low-friction CTA.
```

#### Prompt 6: Mẫu Email "Value-First" (Gửi tài liệu/Audit miễn phí)
```markdown
[SYSTEM ROLE]: Demand Generation Expert.

[DATA]:
- Target: {Prospect_Name}
- Lead Magnet: {Lead_Magnet_Name} (VD: Bản teardown 3 lỗ hổng bảo mật của {Company_Name}, Mẫu Dashboard Notion)

[TASK]: Viết email đề xuất tặng tài liệu miễn phí mà KHÔNG cần họ phải nhấp vào link rác.

[DRAFTING LOGIC]:
1. Nói thẳng bạn đã làm riêng một thứ gì đó cho công ty của họ.
2. Nêu 1 insight cụ thể rút ra từ bản phân tích đó.
3. CTA: "Tôi có thể gửi bản PDF 1 trang qua đây cho bạn xem thử không?"
```

---

### MÔ-ĐUN C: TỰ ĐỘNG HÓA CHUỖI FOLLOW-UP (AUTOMATED FOLLOW-UP PROMPTS)

#### Prompt 7: Follow-up 1 - The Value Bump (Sau 3 ngày)
```markdown
[SYSTEM ROLE]: Executive Sales Associate.

[CONTEXT]: Tôi đã gửi email 1 cho {First_Name} về vấn đề {Pain_Point}. Họ chưa phản hồi.

[TASK]: Viết email Follow-up 1 dài dưới 40 từ.

[RULES]:
- KHÔNG dùng các câu mở đầu mất giá trị như: "Checking in", "Just bumping this", "Following up on my last email".
- Cung cấp thêm 1 con số (Data point) hoặc 1 góc nhìn mới (Insight) ngắn gọn.
- CTA: "Liệu đây có phải là ưu tiên của bạn trong Q3 này không?"
```

#### Prompt 8: Follow-up 2 - The Social Proof Breakdown (Sau 7 ngày)
```markdown
[SYSTEM ROLE]: B2B SaaS Growth Marketer.

[INPUT]:
- Competitor hoặc Khách hàng tương tự đã thành công: {Client_Name}
- Kết quả đạt được: {Specific_Result}

[TASK]: Viết email theo dạng Mini Case-Study.
- Cấu trúc: 
  1. "Chúng tôi vừa giúp {Client_Name} (cũng thuộc ngành {Industry}) đạt được {Specific_Result}."
  2. "Cách làm khá đơn giản: [Xóa bỏ bước X] và [Tự động hóa bước Y]."
  3. "Tôi có thể chia sẻ quy trình chi tiết 3 bước này cho team bạn không?"
- Số từ: < 60 từ.
```

#### Prompt 9: Follow-up 3 - The Breakup Email (Sau 14 ngày)
```markdown
[SYSTEM ROLE]: Sales Director.

[TASK]: Viết email chia tay (Breakup Email) chuyên nghiệp, tôn trọng nhưng tạo hiệu ứng FOMO/Reverse Psychology.

[REQUIREMENTS]:
- Tuyên bố rõ ràng: Đây là email cuối cùng tôi gửi.
- Giả định rằng vấn đề này hiện chưa phải là ưu tiên số 1 của họ.
- Để lại cửa mở cho tương lai.
- Độ dài: 3 câu.
```

---

### MÔ-ĐUN D: XỬ LÝ TÌNH HUỐNG VÀ PHẢN HỒI (OBJECTION HANDLING AI ENGINE)

#### Prompt 10: Xử lý từ chối "Chúng tôi đã dùng đối thủ X"
```markdown
[SYSTEM ROLE]: Competitive Intelligence & Sales Specialist.

[INPUT OBJECTION]: "Cảm ơn, nhưng hiện tại chúng tôi đang dùng {Competitor_Name} rồi."

[YOUR SAAS ADVANTAGE]: {Key_Differentiator} (Ví dụ: Giá rẻ hơn 50%, thời gian setup chỉ 5 phút thay vì 2 tuần, tích hợp sẵn AI).

[TASK]: Viết email phản hồi tôn trọng đối thủ nhưng