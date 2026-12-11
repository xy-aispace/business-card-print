---
name: business-card-print
description: 制作可送印的双面商务/科技名片印前稿。按成品 90×54mm、四周 3mm 出血（画布 96×60mm）、安全区 ≥5mm、边角直角 R0 或圆角 R3、位图 ≥300dpi 的规格，用矢量 HTML/CSS+SVG 排版，导出 front.pdf、back.pdf 与双面 PDF，并生成 vCard 联系人二维码；同时给出 CorelDRAW/印厂核对、文字转曲、CMYK 分色与 PDF/X-4 交印流程。当用户要求设计名片、印刷名片、双面名片 PDF、电子名片二维码、送印名片稿、名片出血/转曲/导出格式时使用。禁止用文生图位图充当送印主稿。
---

# 名片印前矢量排版

## 概览

把真实联系信息排成可送印的双面名片：正面为身份面（logo、姓名、岗位、公司、电话），背面为品牌面（品牌名、几何装饰、vCard 二维码）。主稿必须是可编辑文本 + 矢量路径；文生图位图只作效果参考，不能送印。

## 输入模式（二选一）

- **模式 A · 纯文字描述直接出稿**：风格、配色、版式层级、装饰全部由文字需求描述，从零矢量排版。
- **模式 B · 效果图参考重排**：以所附效果图为参照，只提取风格氛围、配色、层级、字体气质、装饰与边角，按印前规格重新矢量排版。效果图位图不嵌入送印 PDF、不作原稿描摹；文案以文字清单为准，不靠 OCR；透视/斜叠/反光/艺术字只参考氛围，版式平面重排。

## 规格速查

完整尺寸、出血口径、安全区、色彩、转曲与常见问题见 `references/print-spec.md`。核心数值：

- 成品 90×54 mm；出血四周各 3 mm；画布 96×60 mm；安全区距裁切线 ≥5 mm；边角为直角 R0 或圆角 R3，按需求指定。
- 位图 ≥300 dpi（二维码、照片）；矢量图形不涉及位图分辨率。
- 未提供的邮箱/网址不留假占位；二维码只编码确认过的真实字段，成稿后手机实测扫码。

## 工作流

详细步骤、HTML 排版要点、命令与自检清单见 `references/export-pipeline.md`。

1. 核对真实文案，缺项不补造。
2. 复制 `assets/card-template-front.html`、`assets/card-template-back.html`，替换占位文案与配色。
3. 用 `scripts/make_vcard_qr.py` 生成 vCard 二维码 PNG，嵌入背面。
4. 用 `scripts/export_card_pdf.py` 导出正反面矢量 PDF，并按需导 300 dpi PNG 备用预览。
5. 用 `scripts/merge_card_pdf.py` 合并为双面 PDF（页1正面、页2背面）。
6. 按自检清单核对；转曲、RGB→CMYK、PDF/X-4 导出、模切在 CorelDRAW/印厂完成。

## 脚本与资产

- `scripts/make_vcard_qr.py`：vCard → 高清二维码 PNG（依赖 `qrcode[pil]`）。
- `scripts/export_card_pdf.py`：HTML → 矢量 PDF，可选 300 dpi PNG；自动探测 Chrome/Edge/Chromium。
- `scripts/merge_card_pdf.py`：合并正反面 PDF（依赖 `pypdf`）。
- `assets/card-template-front.html`、`assets/card-template-back.html`：可复制改值的矢量排版骨架。

## 能力边界

- 本管线导出的 PDF 为 RGB、文字未轮廓化；环境内不做专业转曲与 CMYK 分色，须交 CorelDRAW / Illustrator / Affinity Designer / Inkscape 或印厂 RIP 完成。
- 若执行环境无代码执行或浏览器渲染能力，无法复现矢量导出：此时 AI 只出版式草图，矢量成稿在桌面矢量软件中完成。
- 立体摆放、材质反光等 mockup 效果图单独生成，不混入送印 PDF。
