# OpenClaw 必备 Skills 列表

| # | Skill 名称 | 功能描述 | 安装命令 |
|---|------------|----------|----------|
| 1 | **agent-browser** | 浏览器自动化，无头浏览器控制，支持语义定位、截图、填表、表单交互、文件上传等 | `npx clawhub@latest install agent-browser` |
| 2 | **tavily-search** | 实时联网搜索，获取最新资讯和数据，解决 Agent 信息滞后问题 | `npx clawhub@latest install tavily-search` |
| 3 | **find-skills** | 自动搜索并安装需要的技能，告诉 Agent 要做什么，它会自动搜索并安装匹配技能 | `npx clawhub@latest install find-skills` |
| 4 | **weather** | 免费天气查询，无需 API 密钥，集成 wttr.in 和 Open-Meteo 两大数据源 | `npx clawhub@latest install weather` |
| 5 | **self-improving-agent** | 内置记忆系统与自我优化机制，交互越多能力越强 | `npx clawhub@latest install self-improving-agent` |
| 6 | **summarize** | 内容总结，快速消化信息降噪，支持网页/文档/视频字幕提取 | `npx clawhub@latest install summarize` |
| 7 | **skill-vetter** | ⚠️ 安全审计技能，安装前检查技能是否包含恶意代码、提示注入等风险 | `npx clawhub@latest install skill-vetter` |
| 8 | **proactive-agent** | 主动规划能力，从被动执行变为主动思考，能记住历史优化行为 | `clawhub install proactive-agent` |
| 9 | **gog** | Google 全家桶自动化（Gmail、日历、Drive、Docs），跨境办公刚需 | `npx clawhub@latest install gog` |

---

## 万能安装命令

```bash
npx clawhub@latest install <skill-slug>
```

示例：
```bash
npx clawhub@latest install agent-browser
npx clawhub@latest install tavily-search
npx clawhub@latest install find-skills
```
