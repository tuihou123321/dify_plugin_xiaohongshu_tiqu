# Dify 工具插件开发说明（XHS 笔记详情 · TikHub V8）

## 0. 当前项目结构
本说明基于你已有的项目目录 `xiaohongshu_tiqu`：
```

xiaohongshu\_tiqu/
├─ \_assets/
│   ├─ icon-dark.svg
│   └─ icon.svg
├─ Dify 工具插件开发说明 (XHS 笔记详情 · TikHub V8)   ← 本文档建议放这里
├─ endpoints/
│   ├─ xiaohongshu\_tiqu.py
│   └─ xiaohongshu\_tiqu.yaml
├─ group/
│   └─ xiaohongshu\_tiqu.yaml
├─ GUIDE.md
├─ main.py
├─ manifest.yaml
├─ PRIVACY.md
├─ README.md
└─ requirements.txt

````

---

## 1. 安装依赖
在项目根执行：
```bash
cd xiaohongshu_tiqu
echo "requests>=2.31.0" > requirements.txt
pip install -r requirements.txt
````

---

## 2. 新增 `provider` 文件夹及配置

在项目根新建 `provider` 文件夹，并创建 `provider/xiaohongshu.yaml`：

```yaml
identity:
  author: ZuoBoss
  name: xiaohongshu
  label:
    zh_Hans: 小红书
    en_US: Xiaohongshu
  description:
    zh_Hans: 通过 TikHub V8 接口按 note_id 查询小红书笔记详情
    en_US: Query Xiaohongshu note detail via TikHub V8 by note_id
  icon: icon.svg

tools:
  - tools/xhs_note_detail.yaml
```

---

## 3. 新增 `tools` 文件夹及 Tool 元数据

在项目根新建 `tools` 文件夹，并创建 `tools/xhs_note_detail.yaml`：

```yaml
identity:
  name: xhs_note_detail
  author: ZuoBoss
  label:
    zh_Hans: 小红书笔记详情查询
    en_US: Xiaohongshu Note Detail
description:
  human:
    zh_Hans: 通过 TikHub V8 根据 note_id 查询小红书笔记详情
    en_US: Query Xiaohongshu note detail via TikHub V8 by note_id
  llm: Return JSON note detail for a given note_id.
parameters:
  - name: note_id
    type: string
    required: true
    label:
      zh_Hans: 笔记ID
    human_description:
      zh_Hans: 小红书笔记的 ID
    placeholder:
      zh_Hans: 例如 6875df9700000000120235cf
    form: llm
extra:
  python:
    source: tools/xhs_note_detail.py
```

---

## 4. 编写 Tool 逻辑文件

创建 `tools/xhs_note_detail.py`（已内置 API Key）：

```python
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
```

---

## 5. 本地快速测试（可选）

```bash
curl -G 'https://api.tikhub.io/api/v1/xiaohongshu/web/get_note_info_v8' \
  -H "Authorization: Bearer 94YVQDlMmiUNrTlL6Ge2l0drnFta0Lr77c116CW7jTAT4UQzJthSyEOXBA==" \
  --data-urlencode "note_id=6875df9700000000120235cf"
```

---

## 6. 调试或打包

* **远程调试**（需要 Dify 后台获取 Debug Key）：

```bash
python -m main
```

* **打包插件**：

```bash
dify plugin package .
```

---

## 7. 在 Workflow 中使用

1. 新建工作流
2. 添加 Tool 节点 → 选择 `小红书笔记详情查询`
3. 将 `note_id` 变量传入
4. 下游节点可直接读取返回 JSON 字段

```
