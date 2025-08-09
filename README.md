# 小红书详情页提取插件 · Xiaohongshu Note Detail Plugin

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Dify Plugin](https://img.shields.io/badge/Dify-Plugin-blue.svg)](https://dify.ai)

**Author:** zuolaoban  
**Version:** 0.0.1  
**Type:** Dify Tool Plugin

## 📖 Description

一个基于 TikHub V8 API 的 Dify 工具插件，用于根据 `note_id` 获取小红书笔记的详细信息。插件支持提取笔记的标题、内容、作者信息、图片链接以及统计数据（点赞、评论、收藏、浏览量）。

A Dify tool plugin based on TikHub V8 API for extracting detailed information of Xiaohongshu (Little Red Book) notes by `note_id`. The plugin supports extracting note title, content, author information, image links, and statistics (likes, comments, collections, views).

## ✨ Features

- 🔍 **根据笔记ID查询详情** - 通过小红书笔记 ID 获取完整笔记信息
- 📊 **结构化数据输出** - 返回标准化的 JSON 格式数据
- 🖼️ **图片链接提取** - 自动提取笔记中的所有图片链接
- 📈 **统计数据获取** - 包含点赞、评论、收藏、浏览量等数据
- ⚡ **高性能API** - 基于 TikHub V8 高速接口
- 🛡️ **错误处理** - 完善的异常处理和超时机制

## 🚀 Quick Start

### 安装依赖

```bash
pip install -r requirements.txt
```

### 打包插件

```bash
dify plugin package /path/to/xiaohongshu_tiqu
```

### 在 Dify 中使用

1. 将生成的 `.difypkg` 文件上传到 Dify 平台
2. 在工作流中添加 "小红书笔记详情查询" 工具节点
3. 输入小红书笔记的 `note_id`
4. 获取结构化的笔记详情数据

## 📋 API 参数

| 参数名 | 类型 | 必填 | 描述 | 示例 |
|--------|------|------|------|------|
| note_id | string | ✓ | 小红书笔记的唯一标识符 | `6875df9700000000120235cf` |

## 📤 输出格式

插件返回的 JSON 数据结构：

```json
{
  "note_id": "6875df9700000000120235cf",
  "title": "笔记标题",
  "content": "笔记内容描述",
  "author": "作者昵称",
  "images": [
    "图片链接1",
    "图片链接2"
  ],
  "stats": {
    "likes": 1796,
    "comments": 3147,
    "collections": 580,
    "views": 0
  },
  "timestamp": 1752508800,
  "raw": "原始API响应数据"
}
```

## 🛠️ 开发和调试

### 本地测试 API

```bash
curl -G 'https://api.tikhub.io/api/v1/xiaohongshu/web/get_note_info_v8' \
  -H "Authorization: Bearer YOUR_API_KEY" \
  --data-urlencode "note_id=6875df9700000000120235cf"
```

### 远程调试

```bash
python -m main
```

## 📁 项目结构

```
xiaohongshu_tiqu/
├── _assets/                    # 图标资源
│   ├── icon-dark.svg
│   └── icon.svg
├── provider/                   # 提供者配置
│   └── xiaohongshu.yaml
├── tools/                      # 工具定义
│   ├── xhs_note_detail.yaml   # 工具元数据
│   └── xhs_note_detail.py     # 工具逻辑实现
├── main.py                     # 主程序入口
├── manifest.yaml               # 插件清单
├── requirements.txt            # 依赖配置
└── README.md                   # 说明文档
```

## 🔧 技术实现

- **API 提供商**: [TikHub V8](https://api.tikhub.io)
- **开发框架**: Dify Plugin SDK
- **HTTP 客户端**: requests
- **数据处理**: 内置数据标准化和异常处理

## ⚠️ 注意事项

- 本插件内置了测试用的 API Key，仅适用于开发测试
- 生产环境建议使用环境变量或配置文件管理 API Key
- API 调用有频率限制，请合理使用
- 确保输入的 `note_id` 格式正确

## 📄 License

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🤝 Contributing

欢迎提交 Issue 和 Pull Request 来改进这个插件！

## 📞 Support

如有问题或建议，请通过以下方式联系：

- 提交 [GitHub Issue](../../issues)
- 邮件联系: your-email@example.com

---

*此插件仅用于学习和研究目的，请遵守相关平台的使用条款和法律法规。*



