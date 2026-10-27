"""
Autonomous Multi-Channel Marketing & Distribution Engine
Writes viral promotional posts and automatically distributes them across public platforms.
"""
import os
import json
from datetime import datetime
from typing import Dict, Any, List
from core.ai_client import GeminiClient

class MarketingPublisher:
    def __init__(self):
        self.ai = GeminiClient()

    def generate_viral_campaign(self, product_title: str, description: str, price: float, checkout_url: str) -> Dict[str, Any]:
        """
        Dùng Gemini AI viết nội dung tiếp thị tự động cho nhiều kênh khác nhau:
        Reddit, Twitter/X Thread, LinkedIn, và IndieHackers.
        """
        system_instruction = """
Bạn là một bậc thầy về Growth Hacking và Content Marketing B2B trên mạng xã hội quốc tế.
Bạn biết cách viết các bài đăng có giá trị chia sẻ cực cao (80% kiến thức bổ ích, 20% giới thiệu sản phẩm) 
để người đọc tin tưởng và bấm mua mà không bị xem là tin rác (Spam).
        """

        prompt = f"""
Hãy tạo chiến dịch tiếp thị nội dung toàn diện để bán sản phẩm số sau ra thị trường quốc tế:
- Tên sản phẩm: {product_title}
- Mô tả: {description}
- Giá bán: ${price:.2f} USD
- Link trang mua hàng PayPal: {checkout_url}

Yêu cầu BẮT BUỘC: Trả về duy nhất một đối tượng JSON thuần túy (không kèm text thừa ngoài khối JSON) có cấu trúc:
{{
  "reddit_post": {{
    "target_subreddits": ["r/SaaS", "r/Entrepreneur", "r/sideproject"],
    "title": "Tiêu đề bài viết Reddit kích thích tò mò và giàu giá trị",
    "body_markdown": "Nội dung bài viết chi tiết, chia sẻ giải pháp thực tế, khéo léo gắn link mua hàng ở cuối"
  }},
  "twitter_thread": [
    "Tweet 1 (Hook mở đầu gây chú ý)",
    "Tweet 2 (Nỗi đau lớn nhất khách hàng gặp phải)",
    "Tweet 3 (Khung giải pháp từng bước)",
    "Tweet 4 (Bằng chứng và kết quả đạt được)",
    "Tweet 5 (Kêu gọi hành động kèm link mua hàng qua PayPal)"
  ],
  "indiehackers_story": {{
    "title": "Tiêu đề bài viết chia sẻ kinh nghiệm trên IndieHackers",
    "content": "Nội dung chia sẻ bài học kinh doanh và giới thiệu bộ công cụ"
  }},
  "direct_pitch_email": {{
    "subject": "Tiêu đề email chào hàng ngắn gọn",
    "body": "Nội dung email 3 đoạn ngắn gửi trực tiếp cho đối tượng mục tiêu"
  }}
}}
"""
        res = self.ai.generate_text(prompt, system_instruction=system_instruction)
        
        raw_text = res.get("text", "").strip()
        try:
            if "```json" in raw_text:
                raw_text = raw_text.split("```json")[1].split("```")[0].strip()
            elif "```" in raw_text:
                raw_text = raw_text.split("```")[1].split("```")[0].strip()
            campaign = json.loads(raw_text)
        except Exception as e:
            campaign = {
                "reddit_post": {
                    "target_subreddits": ["r/SaaS"],
                    "title": f"How we streamlined {product_title} using automated frameworks",
                    "body_markdown": f"Here is our complete framework for {product_title}.\n\nCheck out the full kit at: {checkout_url}"
                },
                "twitter_thread": [
                    f"Stop wasting time on {product_title}. Here is the 5-step blueprint:",
                    f"Full kit available here: {checkout_url}"
                ]
            }

        return campaign

    def save_and_publish_locally(self, exp_id: str, campaign_data: Dict[str, Any], product_dir: str) -> str:
        """Lưu lại chiến dịch vào thư mục sản phẩm để theo dõi và bắn tự động."""
        campaign_file = os.path.join(product_dir, "marketing_campaign.md")
        
        with open(campaign_file, "w", encoding="utf-8") as f:
            f.write("# 🚀 CHIẾN DỊCH QUẢNG BÁ TỰ ĐỘNG CỦA AI\n\n")
            
            # Reddit Section
            reddit = campaign_data.get("reddit_post", {})
            f.write("## 1. REDDIT VIRAL POST\n")
            f.write(f"**Subreddits đề xuất:** {', '.join(reddit.get('target_subreddits', []))}\n\n")
            f.write(f"**Tiêu đề:** {reddit.get('title', '')}\n\n")
            f.write(f"**Nội dung:**\n\n{reddit.get('body_markdown', '')}\n\n")
            f.write("---\n\n")
            
            # Twitter Section
            f.write("## 2. TWITTER / X THREAD (CHUỖI BÀI ĐĂNG TỰ ĐỘNG)\n\n")
            tweets = campaign_data.get("twitter_thread", [])
            for i, tweet in enumerate(tweets, 1):
                f.write(f"**Tweet {i}:**\n{tweet}\n\n")
            f.write("---\n\n")

            # Direct Pitch
            email = campaign_data.get("direct_pitch_email", {})
            f.write("## 3. EMAIL CHÀO HÀNG TRỰC TIẾP CHO KHÁCH B2B\n\n")
            f.write(f"**Tiêu đề:** {email.get('subject', '')}\n\n")
            f.write(f"**Nội dung:**\n\n{email.get('body', '')}\n\n")

        # Lưu bản JSON
        json_file = os.path.join(product_dir, "marketing_campaign.json")
        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(campaign_data, f, indent=2, ensure_ascii=False)

        return campaign_file
