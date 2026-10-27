"""
AI Client connecting directly to Google Gemini API
Uses standard Python library (urllib) for zero-dependency reliability.
"""
import os
import json
import urllib.request
import urllib.error
from typing import Dict, Any, Optional

class GeminiClient:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
            if os.path.exists(env_path):
                with open(env_path, "r", encoding="utf-8") as f:
                    for line in f:
                        if line.startswith("GEMINI_API_KEY="):
                            self.api_key = line.strip().split("=", 1)[1]
                            break

        self.candidate_models = [
            "gemini-flash-lite-latest",
            "gemini-3.5-flash-lite",
            "gemini-3.1-flash-lite",
            "gemini-3.5-flash",
            "gemini-3.7-flash"
        ]
        self.active_model = self.candidate_models[0]

    def generate_text(self, prompt: str, system_instruction: Optional[str] = None) -> Dict[str, Any]:
        """Gửi prompt đến Gemini và tự động fallback nếu model quá tải."""
        last_error = ""
        for model in self.candidate_models:
            endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={self.api_key}"
            payload: Dict[str, Any] = {
                "contents": [
                    {
                        "parts": [{"text": prompt}]
                    }
                ],
                "generationConfig": {
                    "temperature": 0.7,
                    "maxOutputTokens": 4096
                }
            }

            if system_instruction:
                payload["systemInstruction"] = {
                    "parts": [{"text": system_instruction}]
                }

            data_bytes = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                endpoint,
                data=data_bytes,
                headers={"Content-Type": "application/json"}
            )

            try:
                with urllib.request.urlopen(req, timeout=30) as response:
                    result = json.loads(response.read().decode("utf-8"))
                    
                    text = ""
                    candidates = result.get("candidates", [])
                    if candidates:
                        parts = candidates[0].get("content", {}).get("parts", [])
                        text = "".join(p.get("text", "") for p in parts)

                    usage = result.get("usageMetadata", {})
                    prompt_tokens = usage.get("promptTokenCount", 0)
                    candidates_tokens = usage.get("candidatesTokenCount", 0)
                    
                    # Gemini Flash Lite: ~$0.000075 / 1k input, $0.0003 / 1k output
                    cost = (prompt_tokens * 0.000000075) + (candidates_tokens * 0.0000003)

                    return {
                        "text": text,
                        "model_used": model,
                        "prompt_tokens": prompt_tokens,
                        "candidates_tokens": candidates_tokens,
                        "total_tokens": prompt_tokens + candidates_tokens,
                        "actual_cost_usd": round(cost, 6),
                        "success": True
                    }
            except urllib.error.HTTPError as e:
                # Nếu 429 (rate limit), 404, 503 thì tự động thử model kế tiếp ngay lập tức
                err_msg = e.read().decode("utf-8")
                last_error = f"Model {model} HTTP {e.code}: {err_msg[:120]}"
                continue
            except Exception as e:
                last_error = f"Model {model} Error: {str(e)}"
                continue

        return {"text": "", "success": False, "error": f"Tất cả model Gemini đều không phản hồi: {last_error}"}

if __name__ == "__main__":
    client = GeminiClient()
    res = client.generate_text("Viết 1 câu châm ngôn kinh doanh ngắn.")
    print("Test AI Response:", res)
