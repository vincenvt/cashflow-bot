# B2B Outbound Engine: Cold Email Personalization Automation Kit

> **Giá niêm yết:** $39.0 USD  
> **Loại sản phẩm:** TEMPLATE_SUITE (Bộ công cụ & Kịch bản tự động hóa)  
> **Phiên bản:** 2.4 (Cập nhật hỗ trợ GPT-4o & Make.com Webhooks)

---

## TỔNG QUAN SẢN PHẨM

Tỷ lệ phản hồi (Reply Rate) Cold Email thông thường hiện nay chỉ dao động từ **0.5% - 1.5%** do thị trường đã quá bão hòa với các email gửi hàng loạt (blast emails). Việc cá nhân hóa thủ công từng email mất từ 10 - 15 phút/lead, không thể mở rộng (scale) được scale.

**B2B Outbound Engine** giải quyết triệt để vấn đề này. Sản phẩm cung cấp giải pháp tự động hóa end-to-end: tự động thu thập dữ liệu từ LinkedIn/Website của Lead, đẩy qua OpenAI (GPT-4o) với prompt kỹ thuật cao để phân tích context, và tạo ra câu mở đầu (icebreaker) siêu cá nhân hóa theo thời gian thực trước khi đẩy vào kịch bản gửi email (Instantly/Smartlead).

**Kết quả đạt được:**
- **Tăng Tỷ lệ Mở (Open Rate):** Tăng thêm 25-35%.
- **Tăng Tỷ lệ Phản hồi (Reply Rate):** Đạt từ **8% đến 14%**.
- **Tiết kiệm thời gian:** Tiết kiệm 95% thời gian chuẩn bị dữ liệu lead.

---

## THÀNH PHẦN BỘ TEMPLATE SUITE

Sản phẩm bao gồm 6 phần cốt lõi sẵn sàng triển khai ngay:
1. **System Architecture & Data Flow Guide**
2. **Make.com Scenario Blueprint (File JSON Import)**
3. **OpenAI GPT-4o System Prompts Library (Cá nhân hóa chuyên sâu)**
4. **Master Google Sheets / Airtable Database Schema**
5. **Bộ 3 Cold Email Frameworks tích hợp biến động (Dynamic Variables)**
6. **SOP & Troubleshooting Checklist (Quy trình kiểm soát chất lượng AI)**

---

## PHẦN 1: TỔNG QUAN KIẾN TRÚC HỆ THỐNG (SYSTEM ARCHITECTURE)

```
[Lead Source: Apollo/LinkedIn] 
       │
       ▼
[Google Sheets / Airtable Master Database]
       │
       ▼ (Webhook / New Row Trigger)
[Make.com Automation Engine]
       ├──► Step 1: Web Scraping (Apify/ScrapeNinja) -> Lấy dữ liệu Website/LinkedIn
       ├──► Step 2: Data Cleaning -> Lọc bỏ HTML rác & văn bản thừa
       ├──► Step 3: OpenAI GPT-4o API -> Phân tích & Tạo Icebreaker + Signal Analysis
       └──► Step 4: Update Database -> Ghi nhận kết quả & Score chất lượng
       │
       ▼
[Sending Tool: Instantly.ai / Smartlead.ai] -> Bắt đầu Sequence Email
```

---

## PHẦN 2: MAKE.COM SCENARIO BLUEPRINT & KỊCH BẢN TỰ ĐỘNG HÓA

Dưới đây là cấu trúc Blueprint của kịch bản Make.com. Bạn có thể sao chép đoạn JSON cấu hình dưới đây và Import trực tiếp vào Make.com.

### 1. JSON Blueprint Import (Make.com)

```json
{
  "name": "B2B Cold Email Hyper-Personalization Engine",
  "nodes": [
    {
      "id": 1,
      "module": "google-sheets:watch-rows",
      "version": 1,
      "parameters": {
        "sheetId": "YOUR_SPREADSHEET_ID",
        "worksheetId": "Leads",
        "maxResults": 10
      }
    },
    {
      "id": 2,
      "module": "http:make-request",
      "version": 3,
      "metadata": {
        "designer": {
          "x": 300,
          "y": 0
        }
      },
      "parameters": {
        "url": "https://api.apify.com/v2/acts/apify~website-content-crawler/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN",
        "method": "POST",
        "body": "{\n  \"startUrls\": [{\"url\": \"{{1.website_url}}\"}],\n  \"maxCrawlDepth\": 0,\n  \"maxResults\": 1\n}",
        "type": "raw",
        "contentType": "application/json"
      }
    },
    {
      "id": 3,
      "module": "openai-gpt-3:create-chat-completion",
      "version": 1,
      "parameters": {
        "model": "gpt-4o",
        "messages": [
          {
            "role": "system",
            "content": "SYSTEM_PROMPT_PLACEHOLDER"
          },
          {
            "role": "user",
            "content": "Lead Info:\nFirst Name: {{1.first_name}}\nCompany: {{1.company_name}}\nTitle: {{1.title}}\nWebsite Text: {{2.body.text}}\nLinkedIn Activity: {{1.linkedin_raw_text}}"
          }
        ],
        "temperature": 0.3,
        "response_format": { "type": "json_object" }
      }
    },
    {
      "id": 4,
      "module": "google-sheets:update-row",
      "version": 1,
      "parameters": {
        "sheetId": "YOUR_SPREADSHEET_ID",
        "worksheetId": "Leads",
        "rowId": "{{1.__row_number__}}",
        "values": {
          "Icebreaker": "{{3.message.content.icebreaker}}",
          "Company_Insight": "{{3.message.content.company_insight}}",
          "Personalization_Score": "{{3.message.content.score}}",
          "Status": "READY_TO_SEND"
        }
      }
    }
  ]
}
```

---

## PHẦN 3: OPENAI GPT-4O PROMPT ENGINEERING SYSTEM

Để tránh AI viết ra các câu tâng bốc sáo rỗng (ví dụ: *"Tôi rất ấn tượng với công ty của bạn..."*), hệ thống Prompt dưới đây áp dụng kỹ thuật **Context-Constraint Prompting** buộc AI viết theo phong cách tự nhiên, ngắn gọn và có tính tương tác cao.

### System Prompt 1: B2B Icebreaker Generator (JSON Output)

```text
[ROLE]
You are an elite B2B Sales Development Representative (SDR) with 10+ years of experience in high-ticket outbound sales.

[TASK]
Analyze the provided prospect and company context. Generate a hyper-personalized, ultra-natural cold email opening line (icebreaker) and extract key company insights.

[RULES FOR ICEBREAKER]
1. Maximum 1-2 sentences (under 25 words total).
2. Sounds like a human wrote it after reading their website or post for 30 seconds.
3. ABSOLUTELY NO generic compliments (e.g., "I came across your impressive website", "Congrats on the growth").
4. Focus on specific recent news, product features, hiring, unique value propositions, or tech stack mentioned.
5. Tone: Professional, direct, peer-to-peer. No overly enthusiastic jargon ("game-changer", "revolutionary").
6. Written in natural English (or target language).

[OUTPUT FORMAT]
You MUST reply strictly in valid JSON format matching this schema:
{
  "icebreaker": "string",
  "company_insight": "string",
  "relevance_angle": "string",
  "score": "number (1-10 rating of input data quality)"
}

[FEW-SHOT EXAMPLES]

Example 1:
Input: Prospect launches a new AI feature for workflow automation.
Output:
{
  "icebreaker": "Saw you just rolled out the new workflow automation module—looks like a huge time-saver for operations teams.",
  "company_insight": "Recently launched AI workflow automation.",
  "relevance_angle": "Efficiency / Process Optimization",
  "score": 9
}

Example 2:
Input: Prospect hired 5 new SDRs last month based on LinkedIn posts.
Output:
{
  "icebreaker": "Noticed your sales team is scaling rapidly with 5 new SDR openings this month.",
  "company_insight": "Rapid expansion of outbound sales team.",
  "relevance_angle": "Sales scaling / Onboarding",
  "score": 8
}
```

---

## PHẦN 4: MASTER DATABASE SCHEMA (GOOGLE SHEETS / AIRTABLE)

Cấu trúc bảng dữ liệu chuẩn giúp đồng bộ hóa dữ liệu mượt mà giữa Zapier/Make.com, OpenAI và phần mềm gửi Email:

| Column Name | Data Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `lead_id` | String | Mã ID duy nhất | `LEAD_9841` |
| `first_name` | String | Tên | `Alex` |
| `last_name` | String | Họ | `Miller` |
| `email` | String (Email) | Email doanh nghiệp | `alex@acme.com` |
| `company_name` | String | Tên công ty | `Acme Corp` |
| `title` | String | Chức danh | `Head of Growth` |
| `website_url` | URL | Domain công ty | `https://acme.com` |
| `linkedin_text` | Long Text | Nội dung bài đăng gần nhất | `We just raised Series A...` |
| `ai_icebreaker` | Long Text | *Output từ OpenAI API* | `Saw you just closed Series A—congrats on the milestone.` |
| `ai_insight` | Long Text | *Output từ OpenAI API* | `Scaling sales team post-funding.` |
| `ai_score` | Number | Điểm chất lượng dữ liệu | `9` |
| `status` | Enum | Trạng thái xử lý | `PENDING` \| `PROCESSED` \| `FAILED` |

---

## PHẦN 5: BỘ COLD EMAIL FRAMEWORKS TÍCH HỢP BIẾN ĐỘNG

Dưới đây là 3 mẫu Email chuyển đổi cao đã được kiểm chứng, tích hợp thẻ `{{Icebreaker}}` tự động.

### Template 1: The "Problem-Agitate-Solution" (PAS) Hook
*Phù hợp cho: B2B SaaS, Agencies, Dịch vụ Tư vấn High-ticket.*

```text
Subject: {{Company_Name}} + [Tên giải pháp của bạn] / quick question

Hi {{First_Name}},

{{Icebreaker}}

I noticed many {{Title}}s in the [Ngành nghề] space are struggling with [Vấn đề cụ thể, ví dụ: customer acquisition costs spiking on Meta ads].

We helped [Tên Khách Hàng Tương Tự] solve this by [Phương pháp độc quyền/Giải pháp], resulting in [Kịch bản thành công: e.g., 34% drop in CAC within 45 days].

Are you open to a 10-minute chat next Tuesday to see if this makes sense for {{Company_Name}}?

Best,
[Tên của bạn]
```

### Template 2: The "Permission-Based" Short Soft-Sell
*Phù hợp cho: Bán hàng cho Enterprise C-Levels (CEO, CTO, VP).*

```text
Subject: {{First_Name}} - idea for {{Company_Name}}

Hi {{First_Name}},

{{Icebreaker}}

Reason I’m reaching out: we developed a framework that allows [Loại công ty] to [Kết quả chính] without [Nỗi đau lớn nhất].

Mind if I send over a 2-minute video showing how it works? No pressure at all.

Cheers,
[Tên của bạn]
```

---

## PHẦN 6: CHECKLIST VẬN HÀNH & XỬ LÝ LỖI (SOP & TROUBLESHOOTING)

### 1. Checklist Trước Khi Chạy Campaign (Pre-flight