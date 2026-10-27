"""
Autonomous Viral Video Content Scout
Scouts trending short-form video topics and crafts high-retention scripts
in both VIETNAMESE and ENGLISH for TikTok, YouTube Shorts, and Reels.
"""
import uuid
import json
import os
import sys
from datetime import datetime
from typing import Dict, Any, List, Optional

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.ai_client import GeminiClient

VIRAL_TOPIC_NICHES_VI = [
    "Tài Chính Thông Minh & Lãi Kép",
    "Bí Mật Bất Động Sản Dòng Tiền",
    "Kiếm Tiền Online Bằng Trí Tuệ Nhân Tạo",
    "Thương Mại Điện Tử & Bán Hàng Tự Động",
    "Tối Ưu Năng Suất & Kỷ Luật Tài Chính"
]

VIRAL_TOPIC_NICHES_EN = [
    "Automated AI Wealth & Passive Cashflow",
    "Real Estate Secrets of the 1%",
    "How to Make Money with AI Tools in 2026",
    "E-Commerce & Digital Dropshipping Automation",
    "Smart Investing & Compound Interest Blueprint"
]

class VideoContentScout:
    def __init__(self):
        self.ai = GeminiClient()

    def scout_viral_video_package(self, topic: Optional[str] = None, language: str = "vi") -> Dict[str, Any]:
        """
        Dùng Google Gemini nghiên cứu và tạo gói kịch bản video viral hoàn chỉnh
        hỗ trợ cả Tiếng Việt (kênh VN) và Tiếng Anh (kênh Quốc tế).
        """
        lang = language.lower() if language else "vi"
        if not topic or topic == "TỰ ĐỘNG":
            import random
            topic = random.choice(VIRAL_TOPIC_NICHES_EN if lang == "en" else VIRAL_TOPIC_NICHES_VI)

        if lang == "en":
            system_instruction = """
You are a viral Short-form Content Director (YouTube Shorts, TikTok, Reels) with over 50M views.
Your craft is creating high-retention 20-35 second vertical video scripts in natural, punchy American English:
1. Hook in the first 3 seconds to immediately stop scrolling.
2. Short, impactful sentences optimized for pacing and voiceover.
3. Clean Call to Action (CTA) pointing to the link in the bio/description.
            """

            prompt = f"""
Create an ultra-viral short video script about topic: [{topic}].

Output requirement: Return ONLY a raw JSON string (no markdown outside the json block) with this exact schema:
{{
  "title": "Punchy viral hook headline (under 60 chars)",
  "topic": "{topic}",
  "language": "en",
  "hook": "First 3-second shocking statement that stops scrollers",
  "scenes": [
    {{
      "index": 1,
      "caption": "PUNCHY CAPITALIZED TEXT (3-5 WORDS)",
      "voice_text": "Voiceover line for scene 1, fast and engaging."
    }},
    {{
      "index": 2,
      "caption": "KEY INSIGHT",
      "voice_text": "Voiceover explaining the core secret or solution."
    }},
    {{
      "index": 3,
      "caption": "ACTIONABLE VALUE",
      "voice_text": "Voiceover delivering direct benefit."
    }},
    {{
      "index": 4,
      "caption": "LINK IN BIO",
      "voice_text": "Call to action: Click the link in my bio or description to grab the complete free guide right now!"
    }}
  ],
  "hashtags": ["#shorts", "#tiktok", "#ai", "#makemoneyonline", "#finance", "#wealth", "#reels", "#business", "#growth"],
  "youtube": {{
    "title": "High SEO YouTube Shorts Title #shorts",
    "description": "Engaging description with CTA to checkout: https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach",
    "tags": ["shorts", "make money online", "ai tools", "passive income", "finance"]
  }},
  "tiktok": {{
    "caption": "Viral TikTok caption with 4-5 top hashtags and sound recommendation",
    "sound_recommendation": "Trending Phonk / Upbeat Lo-fi",
    "comment_pinned": "👇 Grab the full automated money-making kit via the link in my bio!"
  }},
  "reels": {{
    "caption": "Engaging Instagram/Facebook Reels caption with question to trigger comments."
  }}
}}
"""
        else:
            system_instruction = """
Bạn là Giám đốc Sáng tạo Nội dung Short-form Video (TikTok, YouTube Shorts, Reels) với hàng chục triệu lượt xem.
Kỹ năng của bạn là tạo các kịch bản video ngắn (20 - 35 giây) tiếng Việt có tỷ lệ xem hết (Completion Rate) cao nhất:
1. Hook 3 giây đầu tiên cực mạnh, đánh thẳng vào tò mò hoặc nỗi đau.
2. Lời thoại ngắn gọn, súc tích, ngắt nhịp nhanh, không dùng từ ngữ rườm rà.
3. Kêu gọi hành động (CTA) khéo léo để người xem bấm vào link bio/mô tả.
            """

            prompt = f"""
Hãy sáng tạo 1 kịch bản video ngắn (Shorts/TikTok/Reels) bằng Tiếng Việt về chủ đề: [{topic}].

Yêu cầu định dạng: BẮT BUỘC trả về duy nhất một chuỗi JSON thuần túy (không kèm markdown ngoài khối json) với cấu trúc sau:
{{
  "title": "Tiêu đề giật gân, khơi gợi tò mò (dưới 60 ký tự)",
  "topic": "{topic}",
  "language": "vi",
  "hook": "Câu mở đầu 3 giây cực sốc để giữ người xem không lướt qua",
  "scenes": [
    {{
      "index": 1,
      "caption": "CHỮ IN HOA NỔI BẬT TRÊN MÀN HÌNH (3-5 TỪ)",
      "voice_text": "Lời đọc voiceover cho cảnh này, nhịp điệu nhanh và dứt khoát."
    }},
    {{
      "index": 2,
      "caption": "ĐIỂM NHẤN CẢNH 2",
      "voice_text": "Lời đọc giải thích ngắn gọn bí mật hoặc giải pháp."
    }},
    {{
      "index": 3,
      "caption": "BÍ QUYẾT CỐT LÕI",
      "voice_text": "Lời đọc dẫn dắt vào lợi ích cụ thể."
    }},
    {{
      "index": 4,
      "caption": "BẤM LINK BIO NGAY",
      "voice_text": "Lời kêu gọi hành động: Bấm vào link dưới phần mô tả hoặc bio để nhận ngay trọn bộ hướng dẫn nhé!"
    }}
  ],
  "hashtags": ["#shorts", "#tiktok", "#kiemtienonline", "#taichinh", "#xuhuong", "#ai", "#reels", "#kinhdoanh", "#dautu", "#congnghe"],
  "youtube": {{
    "title": "Tiêu đề chuẩn SEO YouTube Shorts kèm #shorts",
    "description": "Mô tả ngắn gọn hấp dẫn, có lời kêu gọi click link: https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach",
    "tags": ["shorts", "kiếm tiền online", "tài chính", "công nghệ ai", "đầu tư"]
  }},
  "tiktok": {{
    "caption": "Caption TikTok ngắn gọn kèm 4-5 hashtag mạnh nhất và kêu gọi comment",
    "sound_recommendation": "Trending Phonk hoặc Upbeat Lo-fi",
    "comment_pinned": "👇 Link nhận tài liệu và công cụ miễn phí mình để ở trang cá nhân (Bio) nhé cả nhà!"
  }},
  "reels": {{
    "caption": "Caption Instagram/Facebook Reels chi tiết, kêu gọi 'Lưu lại để áp dụng khi cần!'"
  }}
}}
"""
        res = self.ai.generate_text(prompt, system_instruction=system_instruction)
        raw_text = res.get("text", "").strip()

        video_pkg = None
        try:
            if "```json" in raw_text:
                raw_text = raw_text.split("```json")[1].split("```")[0].strip()
            elif "```" in raw_text:
                raw_text = raw_text.split("```")[1].split("```")[0].strip()

            video_pkg = json.loads(raw_text)
        except Exception as e:
            if lang == "en":
                video_pkg = {
                    "title": f"The #1 Wealth Secret for 2026: {topic}",
                    "topic": topic,
                    "language": "en",
                    "hook": "If you are still working 9-to-5 without AI automation, you are leaving 90% of money on the table.",
                    "scenes": [
                      {
                        "index": 1,
                        "caption": "THE 1% SECRET",
                        "voice_text": "The wealthiest people don't work harder, they build automated systems that work for them 24/7."
                      },
                      {
                        "index": 2,
                        "caption": "100% AUTOMATED",
                        "voice_text": "Modern AI algorithms can now scout high-demand markets, write digital products, and drive traffic automatically."
                      },
                      {
                        "index": 3,
                        "caption": "PASSIVE CASHFLOW",
                        "voice_text": "While you sleep, your automated funnel delivers value and captures net profits directly."
                      },
                      {
                        "index": 4,
                        "caption": "GRAB LINK IN BIO",
                        "voice_text": "Click the link in my bio or description to download the complete blueprint today!"
                      }
                    ],
                    "hashtags": ["#shorts", "#tiktok", "#makemoneyonline", "#ai", "#passiveincome", "#wealth", "#finance"],
                    "youtube": {
                      "title": f"The #1 Wealth Secret: {topic} #shorts",
                      "description": f"Learn how to build automated passive cashflow in {topic}. Grab the kit: https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach",
                      "tags": ["shorts", "make money online", "ai tools", "passive income"]
                    },
                    "tiktok": {
                      "caption": f"The automated cashflow formula nobody talks about! #shorts #makemoneyonline #ai #wealth",
                      "sound_recommendation": "Trending Phonk / Upbeat Tech",
                      "comment_pinned": "👇 Grab the full automated kit via the link in bio!"
                    },
                    "reels": {
                      "caption": f"Save this reel before it gets deleted! The exact system for {topic}."
                    }
                }
            else:
                video_pkg = {
                    "title": f"Bí Mật Đột Phá Thu Nhập 2026: {topic}",
                    "topic": topic,
                    "language": "vi",
                    "hook": "Nếu bạn vẫn đang kiếm tiền theo cách cũ, bạn đang mất đi 80% cơ hội!",
                    "scenes": [
                      {
                        "index": 1,
                        "caption": "BÍ MẬT ÍT AI BIẾT",
                        "voice_text": "90% người giàu không làm việc chăm chỉ hơn bạn, họ chỉ dùng công cụ thông minh hơn."
                      },
                      {
                        "index": 2,
                        "caption": "TỰ ĐỘNG HÓA 100%",
                        "voice_text": "Trí tuệ nhân tạo hiện nay có thể tự nghiên cứu thị trường, tự viết nội dung và tự bán hàng 24/7."
                      },
                      {
                        "index": 3,
                        "caption": "TIỀN VỀ MỖI NGÀY",
                        "voice_text": "Trong khi bạn đang ngủ, hệ thống vẫn tự động chốt đơn và quản trị dòng tiền cho bạn."
                      },
                      {
                        "index": 4,
                        "caption": "BẤM LINK BIO NGAY",
                        "voice_text": "Bấm vào đường link ở bio hoặc phần mô tả để nhận ngay bộ quy trình tự động hóa hoàn toàn miễn phí nhé!"
                      }
                    ],
                    "hashtags": ["#shorts", "#tiktok", "#kiemtienonline", "#taichinh", "#xuhuong", "#ai", "#reels", "#kinhdoanh", "#dautu", "#congnghe"],
                    "youtube": {
                      "title": f"Bí Mật Đột Phá Thu Nhập: {topic} #shorts",
                      "description": f"Khám phá cách tự động hóa kiếm tiền trong lĩnh vực {topic}. Bấm vào link dưới bình luận để nhận tài liệu!",
                      "tags": ["shorts", "kiếm tiền online", "tài chính", "công nghệ ai"]
                    },
                    "tiktok": {
                      "caption": f"Bí mật {topic} mà người giàu không nói cho bạn! Xem ngay! #shorts #kiemtienonline #xuhuong",
                      "sound_recommendation": "Trending Phonk Viral",
                      "comment_pinned": "👇 Mình để toàn bộ tài liệu hướng dẫn ở link đầu trang bio nhé!"
                    },
                    "reels": {
                      "caption": f"💡 Đừng bỏ lỡ: Cách tận dụng AI để tối ưu {topic}. Lưu lại video này ngay để không bị trôi mất!"
                    }
                }

        video_pkg["id"] = f"vid_{uuid.uuid4().hex[:8]}"
        video_pkg["language"] = lang
        video_pkg["created_at"] = datetime.utcnow().isoformat()
        return video_pkg

if __name__ == "__main__":
    scout = VideoContentScout()
    pkg_vi = scout.scout_viral_video_package("Tài Chính", "vi")
    print("VI Package:", pkg_vi.get("title"))
    pkg_en = scout.scout_viral_video_package("AI Wealth", "en")
    print("EN Package:", pkg_en.get("title"))
