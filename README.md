# Antigravity 极简省额度配置模板 (Windows)

一套兼顾**开发效率、学术写作质量与主力额度节省**的桌面版 Antigravity 配置模板，采用「主模型控全局 + DeepSeek 接轻量文本 + GeminiDock-Win 接重型任务」的三级分流架构。

## 目录结构

```text
├── AGENTS.md                   # 全局规则（极简原则、文件契约、分级分流、交接触发）
├── mcp_config.example.json     # MCP 配置模板（geminidock-win）
├── scripts/
│   └── deepseek_ask.py         # DeepSeek 官方 API 零依赖桥接脚本（review / delegate / debate）
└── skills/
    ├── academic-writing/       # 学术阅读三层法、零幻觉引用核实、DeepSeek 互审、去 AI 味
    ├── deepseek-collab/        # DeepSeek 协作调用规范
    └── handoff/                # 长对话防爆与交接单（HANDOFF.md）生成规范
```

## 快速复现步骤

1. **替换占位符**：将 `AGENTS.md`、`skills/*/SKILL.md` 和 `mcp_config.example.json` 中的以下占位符替换为你的本机实际路径：
   - `<USER_PROFILE>`：你的用户目录（如 `C:\Users\YourName`）
   - `<PROJECTS_DIR>`：你的工作区根目录（如 `D:\projects`）
   - `<PYTHON_PATH>`：Python 3 解释器路径（如 `python` 或 `D:\Anaconda\python.exe`）
2. **部署全局规则与 Skills**：
   - 将 `AGENTS.md` 复制到 `~/.gemini/config/AGENTS.md`
   - 将 `skills/` 下的文件夹复制到 `~/.gemini/config/skills/`
3. **配置 DeepSeek API**：
   - 在系统环境变量中设置 `DEEPSEEK_API_KEY`（**切勿写入任何配置文件或提交到仓库**）。
   - 将 `scripts/deepseek_ask.py` 放到 `<PROJECTS_DIR>/deepseek_collab/deepseek_ask.py`。
4. **按需安装第三方开源组件（请前往原仓库按官方说明安装）**：
   - **GeminiDock-Win**（复用 Gemini 网页端订阅额度）：`https://github.com/zj895168-SHEEP/geminidock-win`
   - **agy-fast**（批处理工具调用降延迟）：`https://github.com/INK-Q/agy-fast`
   - **Agy Powertools**（客户端增强）：`https://github.com/WhiteBr1ck/agy-powertools`
   - **Computer Use Skill**（桌面自动化）：`https://github.com/shayann07/antigravity-computer-use`
5. **接入 MCP**：参考 `mcp_config.example.json` 将 `geminidock` 写入 `~/.gemini/config/mcp_config.json`，重启 Antigravity 即可生效。
