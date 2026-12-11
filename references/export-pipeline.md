# 矢量排版与导出管线

## 总流程

1. 收集并核对真实文案：姓名、岗位、公司、电话、邮箱（可选）、网址（可选）。缺项不补造。
2. 用 HTML/CSS + 内嵌 SVG 写正反面排版源（模板见 `assets/`）。
3. 生成 vCard 二维码高清 PNG，嵌入背面。
4. 无头浏览器导出矢量 PDF；另导 300 dpi PNG 备用预览。
5. 合并正反面为双面 PDF。
6. 自检 + 交 CorelDRAW/印厂完成转曲、分色、模切。

## 输入模式

- **模式 A · 纯文字描述直接出稿**：风格、配色、版式、装饰全部来自文字需求，从零矢量排版。
- **模式 B · 效果图参考重排**：所附效果图仅作视觉参照，提取风格氛围、配色、版式层级、字体气质、装饰元素与边角类型后重新排版。
  - 效果图位图**不嵌入**送印 PDF，不做原稿描摹；除二维码/照片外，送印 PDF 内不得出现整版位图。
  - 文案以文字清单为准，不靠 OCR 从图中猜；二维码按真实字段重新生成。
  - 透视、斜叠、反光、艺术字只参考氛围，不还原透视角度；版式以平面重排为准。
  - 像素级 1:1 复刻 mockup 不可行；如需精确复刻，在 CorelDRAW/Illustrator 中人工描摹重绘。

## HTML 排版要点

- `@page { size: 96mm 60mm; margin: 0; }`，`.card` 宽高 `96mm × 60mm`，`border-radius: 3mm`。
- 背景渐变/底色铺满整个 96×60 画布（`inset: 0`），不要只铺成品框。
- 文字用原生文本元素；几何图形用 SVG 路径/圆/线/多边形；不要把整版转成图片。
- 字体声明无衬线栈：思源黑体 / Microsoft YaHei / Noto Sans SC / Arial；`print-color-adjust: exact` 保证背景色被打印。
- 关键信息落在安全区（距边 ≥5 mm）；二维码四周留白底 quiet zone。
- 毫米定位，避免用像素绝对尺寸决定印刷位置。

## 脚本用法

### 1. 生成 vCard 二维码

```bash
python scripts/make_vcard_qr.py \
  --fn "张三" --org "北京哈哈哈科技有限公司" \
  --title "销售经理" --tel "18888888888" \
  --out qr-vcard.png
```

可选：`--email`、`--url`、`--size 636`、`--ec M`。

### 2. 导出矢量 PDF + 300 dpi 备用位图

```bash
python scripts/export_card_pdf.py --html front.html --pdf front.pdf --png front-300dpi.png
python scripts/export_card_pdf.py --html back.html  --pdf back.pdf  --png back-300dpi.png
```

浏览器自动探测 Chrome / Edge / Chromium。PDF 由 `--print-to-pdf` 生成，保留文本对象与矢量路径。

### 3. 合并双面 PDF

```bash
python scripts/merge_card_pdf.py --front front.pdf --back back.pdf --out business-card.pdf
```

## 自检清单（导出后、送印前）

- [ ] 画布 96×60 mm，成品 90×54 mm，四边出血各 3 mm，成品框居中。
- [ ] 背景色/装饰铺满出血边，无露白；边角与需求一致（直角 R0 或圆角 R3）。
- [ ] 关键信息在安全区内，不贴边、不压裁切线。
- [ ] 无假占位联系方式；二维码可被手机扫码识别。
- [ ] PDF 内文字为可编辑文本（未被栅格化）；二维码为清晰位图、未变形。
- [ ] 备用位图 1134×709 px（300 dpi），仅作预览。
- [ ] 送印前在 CorelDRAW/印厂完成：文字转曲、RGB→CMYK、PDF/X-4 导出、模切确认。

## 校验 PDF 是否纯矢量（可选）

- 检查 PDF 内是否混入 DCTDecode（JPEG）/ JPXDecode（JPEG2000）整版位图；除二维码/照片外不应有大位图。
- 文本对象应存在且字体已嵌入。
- 本管线导出的 PDF 为 RGB、文字未轮廓化；转曲与分色不在此环境完成。

## 能力边界

- 若执行环境无代码执行 / 浏览器渲染能力，无法复现本管线：此时 AI 只出版式草图，矢量成稿交 CorelDRAW / Illustrator / Affinity Designer / Inkscape 完成。
