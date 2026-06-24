# 职业教育教学成果申报 Skills 工具包

版本：`1.1.0`

本工具包用于中职、高职专科和职业本科教学成果奖申报，包含申报书写作
与教学成果机制图设计两个协同 skill。

## 下载安装包

- [下载 teaching-achievement-skills-v1.1.0.zip](dist/teaching-achievement-skills-v1.1.0.zip)
- SHA-256：`ce41260628da6e4450f761dfcc81bbb5f5b90b93b61afac416d15a6d4fb01afd`

下载后解压并执行 `./install.sh`，也可按下文说明在其他 Coding 工具中加载。

## 包含内容

| Skill | 功能 |
|---|---|
| `vocational-accounting-award-writer` | 读取2026年规则和客户材料，诊断、撰写、修改、检查并整合教学成果申报书 |
| `teaching-achievement-diagram-designer` | 根据已确认终稿生成总体框架图、方案图、机制图、路径图和评价闭环图 |

标准工作顺序：

1. 使用申报写作 skill 完成成果定位和正文。
2. 第一次输出修改稿时，同步输出简版《修改说明与提交前核验清单》。
3. 全文标题序号统一为“一、（一）1.”，最多三级。
4. 将四个1000字栏目控制在970至990字，并设置少量重点加粗。
5. 用户确认正文后，调用机制图 skill 和生图工具生成论文式构图，再叠加
   可编辑中文标签并输出高清PNG。
6. 将图片、图序和图名整合进DOCX。
7. 用户确认申报书终稿后，再询问是否生成不超过5000字的教学成果应用报告。

## 在 Codex 中安装

macOS/Linux：

```bash
./install.sh
```

指定安装目录：

```bash
./install.sh /path/to/skills
```

默认安装到 `${CODEX_HOME:-$HOME/.codex}/skills`。重启或刷新 Codex 后可使用：

```text
$vocational-accounting-award-writer
$teaching-achievement-diagram-designer
```

也可以手动将 `skills/` 下的两个文件夹复制到 Codex skills 目录。

## 在其他 Coding 工具中使用

本包的核心规则均为 Markdown，不依赖 Codex 专有提示词语法。推荐采用项目级
加载方式：

1. 将整个工具包放入项目，例如 `tools/teaching-achievement-skills/`。
2. 将根目录的 `AGENTS.md` 添加到 coding 工具的项目规则或长期上下文。
3. 执行具体任务前，让工具读取相应的 `skills/<名称>/SKILL.md`。
4. `SKILL.md` 引用的 `references/`、`scripts/` 和 `assets/` 均使用相对路径，
   不要只复制单个 `SKILL.md`。

通用启动指令：

```text
先读取 AGENTS.md。
本次使用 skills/vocational-accounting-award-writer/SKILL.md，
严格遵循其中的工作流、字数规则、确认门槛和交付要求。
```

制图指令：

```text
正文已经确认。读取
skills/teaching-achievement-diagram-designer/SKILL.md，
根据终稿调用生图工具形成无文字的论文式构图层，再叠加可编辑中文标签，
生成总体框架图和每项解决方案分图，输出可编辑HTML和高清PNG。
```

如果工具支持项目规则文件，可把 `AGENTS.md` 的内容写入它的项目规则；如果
不支持，直接在新会话第一条消息中要求读取该文件。

## 环境要求

- Python 3.9或更高版本。
- Node.js 18或更高版本。
- Google Chrome，用于将HTML机制图渲染为PNG。
- 支持图像生成的插件或内置 `image_gen`，用于正式图的视觉构图层；若其他
  Coding工具不具备该能力，可退化为确定性HTML/CSS构图。
- Python包 `python-docx`，用于读取和生成DOCX。
- Node包 `playwright`，用于调用Chrome完成HTML截图。
- 若要完成Word逐页视觉检查，还需要当前 coding 工具具备DOCX转PDF或图片的能力。

图表渲染命令：

```bash
node skills/teaching-achievement-diagram-designer/scripts/render_html_diagram.mjs \
  input.html output.png --scale 2
```

若 Node 无法找到 `playwright`，在当前项目安装：

```bash
npm install playwright
```

脚本优先调用系统 Google Chrome，不强制下载 Playwright 浏览器。

## 版本管理

本工具包采用语义化版本：

- 主版本：工作流、字段或交付接口发生不兼容变化。
- 次版本：增加新图型、写作模块或兼容工具。
- 修订版本：修复规则、脚本或排版问题。

版本信息见：

- `VERSION`
- `manifest.json`
- `CHANGELOG.md`
- `SHA256SUMS`

升级时先备份旧 skill 文件夹，再用新版本同名目录整体替换。客户项目、生成的
申报书和图表应存放在 skill 目录之外，不会随升级覆盖。

## 校验

```bash
python3 verify_package.py
```

校验内容包括版本、关键文件和文件哈希。发布或转发前应看到
`Package verification passed`。

## 注意事项

- 客户负责事实、数据、署名、知识产权和最终申报内容。
- 公开获奖案例只用于学习表达和逻辑，不复制其具体观点与事实。
- 申报通知和系统导出表优先于工具包内置规则。
- 不在用户确认申报书终稿前自动生成教学成果应用报告。
- 修改说明默认采用四部分简版，不扩展为复杂审计手册。
- 生图只负责构图和视觉语言，准确中文文字和关键关系必须保持可编辑。
