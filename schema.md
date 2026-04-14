# Knowledge Schema (Optimized)

## Categories

* **Finance**: 涵盖期权策略 (Options)、希腊字母 (Greeks)、Alpha/套利逻辑及 **CPA 财管核心考点**。
* **Technology**: 涵盖 **WebGL/WebGPU 渲染**、Vite/Rolldown 构建工程、Rust 及 **AI Coding Agents (Cursor/MCP)**。
* **Concepts**: 跨学科通用定义、核心公式、架构模式。

## Extraction Rules

对于 `raw/` 目录（包含 `sources/` 和 `link/`）中的内容，应用以下逻辑：

1. **Source Tracking**: 识别文件来源。若来自 `link/`，重点提取理论定义；若来自 `sources/`，重点提取代码实现与实战经验。
2. **Entity Linking**:
   * 强制使用 `[[双括号]]` 链接核心术语。
   * **跨目录关联（核心）**：当处理 `link/` 的理论时，必须检索 `sources/` 中是否存在对应的技术实现，并建立链接。
3. **Hierarchy**: 避免扁平化。如果提到 "Delta"，应将其关联至主页面 `[[Options Greeks]]`。

## Output Template

每个 Wiki 页面须严格遵循以下结构：

* **Summary**: 精炼的定义。
* **Knowledge Mapping**:
  * **Theory (from Link)**: 提取剪藏资料中的学术/理论背景。
  * **Implementation (from Sources)**: 关联你本地代码库中的具体实现逻辑（如 Python 函数、WebGL Shader）。
* **Technical/Formula**:
  * 金融公式使用 LaTeX 渲染（例如：

    \$\$\Delta = \frac{\partial V}{\partial S}\$\$

    ）。
  * 技术实现保留关键代码块。
* **CPA Audit**: 专门标注该条目是否涉及 CPA 考试知识点，并指出当前理解的薄弱项。
* **Related References**: 底部列出所有 \[\[相关页面]]，确保图谱连通性。
