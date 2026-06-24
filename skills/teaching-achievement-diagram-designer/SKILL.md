---
name: teaching-achievement-diagram-designer
description: Design, generate, render, revise, and package Chinese teaching-achievement diagrams from confirmed application or report text. Use when Codex needs to create framework diagrams, mechanism diagrams, solution diagrams, system diagrams, paths, matrices, loops, or timelines for teaching-achievement applications; invoke image generation for academic visual composition; overlay accurate editable Chinese labels and relationships in HTML/CSS; output high-resolution PNG; assign figure numbers and titles; or prepare images for insertion into DOCX.
---

# 教学成果机制图设计

## 定位

根据已确认的教学成果文本生成论文式、研究报告式和申报材料式图表。图必须
忠实表达原文关系、可编辑、可重新渲染，并适合插入A4 Word文档。

本 skill 不负责改写成果主线。正文仍在变动时，只输出图表清单和判型卡；
正文达到 `CONFIRMED` 或 `FINAL` 后再生成正式图。

## 默认输入

- 已确认的成果名称和核心概念；
- 成果简介；
- 教学问题与解决方案；
- 创新点和推广效果；
- 需要插图的栏目及已有图序。

缺少局部信息时，从终稿中提取，不重复向用户索取。两种构图会改变原意时，
才提供简短方案供用户选择。

## 标准图表包

1. 成果总体框架图一张。
2. 每项解决方案各一张方案图。
3. 成果报告需要时追加机制图、路径图、评价闭环图或时间轴。

不要把四项方案挤进一张复杂总图。采用“总图+分图”。

## 制图路由

正式图默认采用“生图构图层 + HTML可编辑信息层”：

1. 先完成语义判型和文字脚本。
2. 调用 `$imagegen`，使用内置 `image_gen` 生成无中文文字的学术化视觉
   构图层或风格参考。
3. 检查生成图是否保持原文的主体、方向、先后、层级和对应关系。
4. 使用HTML/CSS叠加准确中文标签、关键节点、连接线、图序和图名。
5. 渲染高清PNG并插入DOCX。

如果图像生成无法稳定表达精确关系，不强行采用生成结果。可以只把生图结果
作为配色、质感和空间构图参考，最终关系由确定性HTML/CSS完成。不得为了
“调用生图”而牺牲语义准确性。

## 语义判型

制作前读取 `references/diagram-grammar.md`，为每张图写判型卡：

```text
图序与图名：
对应正文：
核心命题：
主要实体：
主要关系：
选用图型及理由：
阅读顺序：
节点与分组：
连线或对应关系：
必须保留术语：
不得添加的关系：
```

## 视觉要求

- 图像生成层负责整体视觉气质、空间构图和无文字形态；HTML/CSS负责准确
  文字、关键节点、颜色、尺寸和连接关系。
- 图面像论文机制图，不像PPT页面、封面、看板或卡片汇报页。
- 每图只证明一个核心命题。
- 通过位置、对齐、色阶、线条和留白表达层级。
- 不使用PPT标题条、仪表盘、汇报卡片网格、商务信息看板和页面式大标题。
- 不使用复杂渐变、立体按钮、剪贴画、装饰图标和大面积阴影。
- 不把所有节点画成相同圆角卡片，不使用“标题+四张卡片+底部总结”的
  常见演示文稿构图。
- 箭头只用于真实方向；对应关系优先用对齐、编号和色彩。
- 节点主标签原则上不超过16个汉字。
- 字号按插入A4文档后仍可阅读设计，中文字体优先使用系统黑体、宋体。
- 同一项目使用统一的配色、线宽、图题格式和编号格式。

## HTML规范

- 每图一个自包含HTML。若采用生图构图层，将最终选定图片转为本地资源或
  嵌入HTML，不依赖外部网络。
- 固定画布宽度，正文图建议 `1200×520` 至 `1400×760`。
- 使用CSS变量统一颜色、字号和线宽。
- 默认在HTML画布底部设置独立图题区，写明图序和图名；图题区与机制图
  主体留出间距，不作为图中节点。若申报系统明确不计图题字数，也可改用
  Word正文图题。
- HTML正文只保留图形，不增加操作说明。
- 线条可用CSS边框、伪元素或绝对定位元素；避免不可维护的内联SVG。
- 必须设置白色或浅色背景，保证打印。

## 生图提示词

读取 `$imagegen` 的说明并使用内置图像生成工具。每张图单独生成，不把多张
方案图合成一张。提示词至少写明：

```text
Use case: infographic-diagram
Asset type: Chinese teaching-achievement application mechanism diagram visual base
Primary request: 根据已确认的图表脚本生成论文式机制图构图，不生成文字
Style/medium: academic research diagram, editorial information design, flat 2D
Composition/framing: 单幅完整构图，明确留出中文标签区域
Color palette: 克制的教育研究配色，白色或浅色背景
Constraints: 保留指定主体数量、方向、层级和分组；无中文、无英文、无数字
Avoid: PowerPoint slide, title banner, dashboard, card grid, glossy 3D, icons,
watermark, decorative slogan
```

生成后必须检查：

- 主体数量和区域是否正确；
- 是否出现擅自增加的箭头、循环或因果；
- 是否误生成文字、水印或PPT式标题区；
- 是否给HTML中文标签留下足够空间；
- 缩放到A4正文宽度后是否仍有清晰层级。

不合格时只做一次针对性重生成；仍不合格则改用确定性HTML构图。

## 渲染

生成HTML后运行：

```bash
node scripts/render_html_diagram.mjs input.html output.png --scale 2
```

渲染后检查：

- 图面完整，无裁切和滚动条；
- 文字无溢出、断字和遮挡；
- 连线与节点关系准确；
- 缩小至A4正文宽度后仍可读；
- PNG与HTML一致。

## DOCX交付接口

向申报写作 skill 返回：

- 图序，例如“图1”；
- 图名，例如“数智赋能、增值评价驱动的中职智慧课堂通用范式”；
- PNG绝对路径；
- HTML绝对路径；
- 生图构图层路径或“仅作风格参考”的说明；
- 最终生图提示词；
- 建议插入位置；
- 正文引用句。

插入Word时采用：

```text
图1  数智赋能、增值评价驱动的中职智慧课堂通用范式
```

图居中。正文在图前先出现“如图1所示”等引用。图序必须连续，不重复，
不跳号。若图题已在图片底部呈现，Word中不重复添加第二个图题。

## 交付目录

```text
07_图表/
├── 00_图表清单.md
├── 00_生图提示词.md
├── 图1_视觉构图层.png
├── 图1_成果总体框架.html
├── 图1_成果总体框架.png
├── 图2_方案一.html
├── 图2_方案一.png
└── ...
```

只保留最终采用的构图层、HTML、PNG、图表清单和提示词。废弃变体、过程
截图和临时文件不进入最终目录。
