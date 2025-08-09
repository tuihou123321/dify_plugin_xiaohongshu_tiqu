from collections.abc import Generator
from typing import Any, Dict, List
import requests

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

# ⚠️ 按你的要求内置 API Key（仅便于测试，不推荐生产）
API_KEY = "94YVQDlMmiUNrTlL6Ge2l0drnFta0Lr77c116CW7jTAT4UQzJthSyEOXBA=="
BASE_URL = "https://api.tikhub.io"
ENDPOINT = "/api/v1/xiaohongshu/web/get_note_info_v8"

class XhsNoteDetailTool(Tool):
    def _normalize(self, raw: Dict[str, Any]) -> Dict[str, Any]:
        try:
            data = raw.get("data") or []
            data0 = data[0] if isinstance(data, list) and data else {}
            note_list = data0.get("note_list") or []
            note0 = note_list[0] if isinstance(note_list, list) and note_list else {}
        except Exception:
            return {"raw": raw, "error": "Unexpected response shape"}

        images: List[str] = []
        for img in note0.get("images_list") or []:
            if not isinstance(img, dict):
                continue
            images.append(img.get("original") or img.get("url") or "")

        return {
            "note_id": note0.get("id") or "",
            "title": note0.get("title") or "",
            "content": note0.get("desc") or "",
            "author": (note0.get("user") or {}).get("nickname") or "",
            "images": [u for u in images if u],
            "stats": {
                "likes": note0.get("liked_count") or 0,
                "comments": note0.get("comments_count") or 0,
                "collections": note0.get("collected_count") or 0,
                "views": note0.get("view_count") or 0,
            },
            "timestamp": note0.get("time") or 0,
            "raw": raw,
        }

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        note_id = tool_parameters["note_id"]
        url = f"{BASE_URL}{ENDPOINT}"
        headers = {"Authorization": f"Bearer {API_KEY}"}
        params = {"note_id": note_id}

        try:
            resp = requests.get(url, headers=headers, params=params, timeout=12)
            resp.raise_for_status()
            data = resp.json()
        except requests.exceptions.HTTPError as e:
            yield self.create_text_message(f"[XHS] HTTP错误: {e.response.status_code} {e.response.text}")
            return
        except requests.exceptions.Timeout:
            yield self.create_text_message("[XHS] 请求超时，请稍后重试")
            return
        except Exception as e:
            yield self.create_text_message(f"[XHS] 未知错误: {str(e)}")
            return

        normalized = self._normalize(data)
        yield self.create_json_message(normalized)