# business-card-print

名片印前矢量排版 Skill：把真实联系信息排成**可送印的双面名片印前稿**，输出正面 PDF、背面 PDF 与合并后的双面 PDF，并生成 vCard 联系人二维码。

主稿必须是可编辑文本 + 矢量路径；文生图位图只可作效果参考，**不能充当送印主稿**。

## 用途

- 按国内横版商务名片规格出稿：成品 90 × 54 mm、四周 3 mm 出血（画布 96 × 60 mm）、关键信息距裁切线 ≥ 5 mm、边角直角 R0 或圆角 R3、位图 ≥ 300 dpi。
- 两种输入模式：
  - **模式 A · 纯文字描述直接出稿**：风格、配色、版式层级、装饰全部由文字需求描述，从零矢量排版。
  - **模式 B · 效果图参考重排**：所附效果图仅提取风格氛围、配色、层级、字体气质与装饰，按印前规格重新矢量排版；效果图位图不嵌入送印 PDF，文案以文字清单为准，不靠 OCR。
- 配套交付：vCard 二维码 PNG、正反面矢量 PDF、双面合并 PDF、300 dpi 预览位图，以及 CorelDRAW / 印厂核对、文字转曲、CMYK 分色、PDF/X-4 交印流程说明。
- 信息缺失原则：未提供的邮箱、网址等**不留假占位**；二维码只编码已确认的真实字段。

完整规格见 [`references/print-spec.md`](references/print-spec.md)，详细流程与自检清单见 [`references/export-pipeline.md`](references/export-pipeline.md)。

## 安装方式

本目录即 Skill 根目录（根下有 `SKILL.md`），整体复制到 WorkBuddy 的 skills 目录即可。

**用户级（所有项目可用）**

```bash
# 从 Git 仓库安装（仓库根即 Skill 根）
git clone git@gitee.com:daota-ai/business-card-print.git ~/.workbuddy/skills/business-card-print
```

Windows 路径为 `C:\Users\<用户名>\.workbuddy\skills\business-card-print`。若目录已存在，先删除或改用复制方式覆盖。

**项目级（仅当前项目可用）**

将整个 `business-card-print` 目录复制到项目根目录下的 `.workbuddy/skills/business-card-print/`。

**手动复制**

直接把本目录（含 `SKILL.md`、`assets/`、`references/`、`scripts/`）复制到上述任一 skills 目录，目录名保持 `business-card-print`。安装后重新载入会话，Skill 即可被识别。

## 依赖准备

```bash
pip install "qrcode[pil]" pypdf
```

| 依赖 | 用途 | 使用脚本 |
|---|---|---|
| `qrcode[pil]`（含 Pillow） | 生成 vCard 二维码 PNG | `make_vcard_qr.py` |
| `pypdf` | 合并正反面 PDF | `merge_card_pdf.py` |
| Chrome / Edge / Chromium | 无头渲染 HTML → 矢量 PDF / PNG | `export_card_pdf.py` |

浏览器由脚本自动探测常见安装路径及 PATH；环境中至少需安装其一。仅使用模板排版、不执行脚本时无需 Python 依赖。

## 使用方法

在对话中直接描述名片需求（如"帮我做一张双面科技风名片并给送印稿"），Skill 会被自动触发。也可手动调用脚本完成管线：

```bash
# 1. 生成 vCard 二维码（可选字段：--email、--url、--size 636、--ec M）
python scripts/make_vcard_qr.py \
  --fn "张三" --org "北京哈哈哈科技有限公司" \
  --title "销售经理" --tel "18888888888" \
  --out qr-vcard.png

# 2. 导出正反面矢量 PDF，并附 300 dpi 预览 PNG
python scripts/export_card_pdf.py --html front.html --pdf front.pdf --png front-300dpi.png
python scripts/export_card_pdf.py --html back.html  --pdf back.pdf  --png back-300dpi.png

# 3. 合并为双面 PDF（第 1 页正面、第 2 页背面）
python scripts/merge_card_pdf.py --front front.pdf --back back.pdf --out business-card.pdf
```

HTML 排版从 [`assets/card-template-front.html`](assets/card-template-front.html) 与 [`assets/card-template-back.html`](assets/card-template-back.html) 复制后替换占位文案与配色。排版要点：`@page { size: 96mm 60mm; margin: 0; }`，背景铺满 96 × 60 画布，文字用原生文本元素，几何图形用 SVG 路径。

## 目录结构

```text
business-card-print/
├── SKILL.md                          # Skill 定义与触发词（AI 读取）
├── README.md                         # 本说明
├── assets/
│   ├── card-template-front.html      # 正面矢量排版模板
│   └── card-template-back.html       # 背面矢量排版模板
├── references/
│   ├── print-spec.md                 # 印前规格参考
│   └── export-pipeline.md            # 导出流程与自检清单
└── scripts/
    ├── make_vcard_qr.py              # vCard → 二维码 PNG
    ├── export_card_pdf.py            # HTML → 矢量 PDF / 300 dpi PNG
    └── merge_card_pdf.py             # 正反面 PDF 合并
```

## 能力边界

- 本管线导出的 PDF 为 **RGB、文字未轮廓化**；文字转曲、RGB → CMYK 分色、PDF/X-4 导出、模切工艺确认须在 CorelDRAW / Illustrator / Affinity Designer / Inkscape 或印厂完成。
- 若执行环境无代码执行或浏览器渲染能力，只能出版式草图，矢量成稿需在桌面矢量软件中完成。
- 立体摆放、材质反光等 mockup 效果图单独生成，不混入送印 PDF。
- 成稿后须用手机实测扫码，确认二维码可保存联系人。

## 许可证

见 [`LICENSE`](LICENSE)。
