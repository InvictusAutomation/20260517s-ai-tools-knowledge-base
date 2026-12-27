> 2026 年 3 月调研存档。文中的集成计划未实测，浏览器工具是否依赖截图取决于具体用法。

# PageAgent 研究报告

> 阿里开源 PageAgent 分析及 OpenClaw 集成方案

## 一、PageAgent 是什么？

**PageAgent** 是阿里巴巴开源的纯前端 JavaScript GUI 智能体框架。

GitHub: https://github.com/alibaba/page-agent  
官网: https://alibaba.github.io/page-agent/

### 核心理念

> The GUI Agent Living in Your Webpage（住在你网页里的 GUI 智能体）

让 AI Agent 直接"住进"网页里面，用自然语言控制网页界面。

## 二、传统方案 vs PageAgent

### 传统方案的问题

- Selenium、Playwright、browser-use 等
- 从"外面控制浏览器"，像隔着玻璃操作键盘
- 需要浏览器插件、Python 环境、截图

### PageAgent 的创新

- 直接读取和操作页面 DOM
- 不需要截图
- 纯前端 JavaScript
- 轻量嵌入

## 三、技术架构

### 核心模块

```
packages/
├── core/              # 核心 Agent 逻辑（无 UI）
├── page-agent/       # 带内置 UI 面板的主入口
├── page-controller/   # DOM 操作层（独立于 LLM）
├── ui/                # 面板 UI（与 Agent 解耦）
├── llms/              # LLM 客户端适配层
└── extension/        # Chrome 扩展（多 Tab 支持，WIP）
```

### 工作流程

1. 读取页面 DOM 结构
2. 清理后的 DOM 发送给 LLM
3. LLM 决策操作步骤
4. PageAgent 执行操作
5. 返回结果

### 关键亮点

- **不依赖截图**：直接用 DOM 结构
- **BYOK 架构**：Bring Your Own Key
- **支持任何兼容 OpenAI 接口的 LLM**

## 四、OpenClaw 集成方案

### 方案一：Skill 封装（推荐快速实现）

创建 OpenClaw Skill，封装浏览器控制能力：

```
page-agent-skill/
├── SKILL.md
└── scripts/
    └── page-agent.js
```

**触发条件**：
- "操作网页"
- "点击按钮"
- "填写表单"
- "抓取网页数据"
- "帮我登录"

### 方案二：利用现有 Browser 能力

OpenClaw 已有 browser 控制能力，可以：
- 使用 `browser` 工具进行 DOM 操作
- 结合 OpenClaw 的 LLM 能力实现 PageAgent 逻辑

**实现方式**：
1. 在 Skill 中封装 DOM 操作指令
2. 使用 OpenClaw 的 LLM 进行决策
3. 通过 browser 工具执行操作

### 方案三：MCP Server（高级实现）

创建 PageAgent 风格的 MCP Server：
- 独立于 OpenClaw 运行
- 提供更丰富的 DOM 操作能力
- 支持复杂自动化场景

## 五、实施计划

### Phase 1: Skill 封装（立即可做）
- [x] 研究 PageAgent 原理
- [x] 分析 OpenClaw 现有能力
- [ ] 创建 page-agent-skill
- [ ] 实现基本 DOM 操作封装

### Phase 2: 增强能力
- [ ] 添加自然语言解析
- [ ] 支持复杂操作指令
- [ ] 添加错误处理和重试

### Phase 3: 高级功能
- [ ] MCP Server 实现
- [ ] 多页面操作支持
- [ ] 表单自动填写

## 六、OpenClaw Browser 现状

当前 OpenClaw 已有 browser 工具：
- `browser.snapshot` - 获取页面快照
- `browser.act` - 执行浏览器操作
- `browser.navigate` - 导航到 URL

**与 PageAgent 的区别**：
| 特性 | OpenClaw Browser | PageAgent |
|------|------------------|-----------|
| DOM 操作 | 通过 CDP | 直接 DOM |
| 截图 | 需要 | 不需要 |
| 轻量级 | 较重 | 轻量 |
| 集成方式 | 内置工具 | 前端库 |

## 七、参考资源

- [PageAgent GitHub](https://github.com/alibaba/page-agent)
- [PageAgent 官网](https://alibaba.github.io/page-agent/)
- [browser-use 项目](https://github.com/browser-use/browser-use)
