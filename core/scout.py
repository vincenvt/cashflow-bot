"""
Dynamic Multi-Industry Opportunity Scout
Uses Google Gemini to research high-demand monetization opportunities across ANY industry.
"""
import uuid
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from core.ai_client import GeminiClient

class OpportunityScout:
    def __init__(self):
        self.ai = GeminiClient()

    def scout_opportunities(self, industry: str = "TỰ ĐỘNG (BẤT KỲ NGÀNH NGHỀ GÌ)") -> List[Dict[str, Any]]:
        """
        Dùng Google Gemini quét và phân tích cơ hội kinh doanh số trong bất kỳ ngành nghề nào.
        """
        system_instruction = """
Bạn là Giám đốc Nghiên cứu Thị trường & Đổi mới Sáng tạo của một quỹ đầu tư công nghệ số.
Nhiệm vụ của bạn là tìm kiếm các ngách sản phẩm số, công cụ micro-tool, dữ liệu làm giàu hoặc tài liệu chuyên sâu 
mà khách hàng trên thế giới sẵn sàng trả tiền từ $9 đến $49 USD qua thẻ/PayPal.
        """

        prompt = f"""
Hãy nghiên cứu và đề xuất 3 cơ hội kinh doanh số sinh lời cao trong lĩnh vực: [{industry}].
Nếu là 'TỰ ĐỘNG (BẤT KỲ NGÀNH NGHỀ GÌ)', hãy tự động chọn 3 ngành đang có nhu cầu cao nhất (ví dụ: Bất động sản, Thương mại điện tử, Tài chính cá nhân, Tiếp thị số B2B, Tự động hóa quy trình...).

Yêu cầu định dạng: BẮT BUỘC trả về duy nhất một mảng JSON thuần túy (không kèm markdown ngoài khối json) chứa đúng 3 object với các trường:
[
  {{
    "title": "Tên sản phẩm/dịch vụ cụ thể bằng tiếng Anh",
    "niche": "Tên ngành nghề",
    "deliverable_type": "DIGITAL_BUNDLE hoặc CODE_TOOL hoặc DATASET hoặc TEMPLATE_SUITE",
    "target_price": 9.00,
    "estimated_token_cost": 0.005,
    "demand_score": 9.2,
    "description": "Mô tả chi tiết giải quyết nỗi đau gì của khách hàng"
  }}
]
"""
        res = self.ai.generate_text(prompt, system_instruction=system_instruction)
        
        # Parse JSON từ câu trả lời của AI
        scouted_list = []
        try:
            raw_text = res.get("text", "").strip()
            # Lọc bỏ markdown code blocks nếu có
            if "```json" in raw_text:
                raw_text = raw_text.split("```json")[1].split("```")[0].strip()
            elif "```" in raw_text:
                raw_text = raw_text.split("```")[1].split("```")[0].strip()

            parsed = json.loads(raw_text)
            for item in parsed:
                opp_id = f"exp_{uuid.uuid4().hex[:8]}"
                item["id"] = opp_id
                item["scouted_at"] = datetime.utcnow().isoformat()
                item["break_even_sales"] = 1
                scouted_list.append(item)
        except Exception as e:
            # Fallback nếu AI trả về lỗi định dạng
            scouted_list = [
                {
                    "id": f"exp_{uuid.uuid4().hex[:8]}",
                    "title": f"Complete {industry} AI Automation Playbook & Templates",
                    "niche": industry,
                    "deliverable_type": "DIGITAL_BUNDLE",
                    "target_price": 24.99,
                    "estimated_token_cost": 0.005,
                    "demand_score": 8.8,
                    "description": f"Bộ công cụ và quy trình tự động hóa toàn diện cho ngành {industry}.",
                    "scouted_at": datetime.utcnow().isoformat(),
                    "break_even_sales": 1
                }
            ]

        return scouted_list

    def scout_new_opportunities(self) -> List[Dict[str, Any]]:
        """Hàm tương thích ngược với chu trình cũ."""
        return self.scout_opportunities("TỰ ĐỘNG (BẤT KỲ NGÀNH NGHỀ GÌ)")
