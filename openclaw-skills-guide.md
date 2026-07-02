# OpenClaw 新手必备 Skills 指南

> 来源：https://www.freedidi.com/23203.html
> 更新时间：2026年3月15日

---

## 一、OpenClaw 安装与升级

### 首次安装

```powershell
iwr -useb https://openclaw.ai/install.ps1 | iex
```

**闪退解决方法：**
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 升级 OpenClaw

```powershell
# 1. 打开 PowerShell（管理员模式）
# 2. 执行升级命令
npm install -g openclaw@latest

# 3. 检查版本
openclaw --version

# 4. 重启 OpenClaw
openclaw gateway
```

**推荐版本：** v2026.3.7 或更高

---

## 二、模型选择建议

| 推荐模型 | 说明 |
|----------|------|
| **OpenAI** | 浏览器自动化兼容性最好 |
| **GPT-5.3/5.4 Codex** | 浏览器自动化效果最佳 |

> ⚠️ 建议选择 OpenAI 服务商，因为 GPT-5.3/5.4 Codex 在浏览器自动化方面兼容性和效果最好

---

## 三、必备 Skills 列表

| # | Skill 名称 | 功能描述 | 安装命令 |
|---|------------|----------|----------|
| 1 | **Agent Browser** | 浏览器自动化，无头浏览器控制，支持语义定位、截图、填表、表单交互、文件上传等 | `npx clawhub@latest install agent-browser` |
| 2 | **Tavily Web Search** | 实时联网搜索，获取最新资讯和数据，解决 Agent 信息滞后问题 | `npx clawhub@latest install tavily-search` |
| 3 | **find-skills** | 自动搜索并安装需要的技能，告诉 Agent 要做什么，它会自动搜索并安装匹配技能 | `npx clawhub@latest install find-skills` |
| 4 | **weather** | 免费天气查询，无需 API 密钥，集成 wttr.in 和 Open-Meteo 两大数据源 | `npx clawhub@latest install weather` |
| 5 | **self-improving-agent** | 内置记忆系统与自我优化机制，交互越多能力越强 | `npx clawhub@latest install self-improving-agent` |
| 6 | **summarize** | 内容总结，快速消化信息降噪，支持网页/文档/视频字幕提取 | `npx clawhub@latest install summarize` |
| 7 | **skill-vetter** | ⚠️ 安全审计技能，安装前检查技能是否包含恶意代码、提示注入等风险 | `npx clawhub@latest install skill-vetter` |
| 8 | **Proactive Agent** | 主动规划能力，从被动执行变为主动思考，能记住历史优化行为 | `clawhub install proactive-agent` |
| 9 | **gog** | Google 全家桶自动化（Gmail、日历、Drive、Docs），跨境办公刚需 | `npx clawhub@latest install gog` |

---

## 四、Skill 详细介绍

### 1. Agent Browser
- **功能**：让 AI Agent 拥有人类级的浏览器操作能力
- **技术**：基于 Rust 开发，底层依托 Playwright/Puppeteer
- **核心能力**：
  - 网页导航与浏览
  - 表单全交互（填写、勾选、提交）
  - 元素操作（单击、双击、拖放、文件上传）
  - 内容留存（截图、录屏、PDF导出）
  - 高级控制（执行 JavaScript、HTTP 代理）
  - 会话管理（Cookie 免密登录、多实例独立认证）

### 2. Tavily Web Search
- **功能**：OpenClaw 的"实时信息大脑"
- **特点**：联网搜索，解决 Agent "闭眼编"和信息滞后问题

### 3. find-skills
- **功能**：让 Agent 自动去 ClawHub 搜索并安装需要的技能
- **用法**：告诉 Agent "我要做 XX 事"，它会自动搜索、推荐、安装

### 4. weather
- **特点**：
  - 零门槛：免费，无需注册，无需 API 密钥
  - 双数据源：集成 wttr.in 和 Open-Meteo

### 5. self-improving-agent
- **定位**：OpenClaw 的"智能进化引擎"
- **特点**：区别于传统固定流程自动化，实现真正的动态智能升级

### 6. summarize
- **支持格式**：网页、文档（Word/PDF）、邮件、长文本、视频字幕（需搭配 OCR）

### 7. skill-vetter ⚠️
- **功能**：安全审计，检查恶意指令与风险
- **建议**：频繁安装社区技能时，必装！优先级可排在所有技能之前

### 8. Proactive Agent
- **功能**：给 Agent 加"自主思考"能力
- **特点**：从被动执行到主动规划，记住历史、优化行为

### 9. gog
- **支持功能**：
  - Gmail：自动收发邮件、筛选垃圾邮件、提取附件/关键信息
  - Google 日历：创建日程、提醒、同步会议
  - Google Drive/Docs：新建文档、填充内容、分享权限、备份文件
- **适用人群**：跨境电商、海外开发者、外企办公人员

---

## 五、万能安装命令

```bash
npx clawhub@latest install <skill-slug>
```

后面 `<skill-slug>` 改成对应的 skill 名称即可。

---

## 六、推荐资源

- **GitHub 榜单**：https://github.com/VoltAgent/awesome-openclaw-skills
- **模型评测**：https://pinchbench.com/

---

## 七、创建 API Key

- **OpenAI API Key**：https://platform.openai.com/settings/organization/api-keys

---

*文档最后更新：2026年3月15日*
