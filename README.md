<p align="center">
  <img src="assets/clove-night.svg" width="100%" alt="Hi, I’m Clove. · Rust / AstrBot / Web Extensions" />
</p>

<img align="right" src="assets/coding-anime.gif" width="18%" alt="从屏幕前探头的小猫" />

## 你好，我是 Clove.

我写 Rust 全栈应用，也给 AstrBot 做插件。群里经常要传图、查用量，我就把这些事做成了聊天指令。

- **Rust 全栈** · 在 sycdn 里用 Axum 写接口，用 Leptos 做控制台，搭配 PostgreSQL、Redis 和 Nginx。
- **机器人与 AI** · 把图片上传、API 用量报表和 Agent 任务接进群聊。
- **浏览器扩展** · 让 Wallpaper Engine 里的图片、视频和网页壁纸直接在字游次元里播放。

我还在探索 PostgreSQL 与 Redis 的性能调优，以及怎样让机器人在执行长任务时也能及时回消息。

[项目](#user-content-projects)　·　[技术栈](#user-content-stack)　·　[贡献记录](#user-content-activity)　·　[联系我](#user-content-contact)

<a id="projects"></a>

## 精选项目

| 项目 | 可以做什么 |
| :--- | :--- |
| [WordPlay 壁纸](https://github.com/2164312714-svg/wordplay-wallpaper-extension) | 在 Chrome 或 Edge 里，把本地图片、视频和网页壁纸设成字游次元的背景。[下载扩展](https://github.com/2164312714-svg/wordplay-wallpaper-extension/releases/latest) |
| [SCDN 图床](https://github.com/2164312714-svg/astrbot_plugin_scdnimg_bed) | 在群里回复一张图，发送 `/图床上传` 就能拿到链接。也能查图片信息、把链接转回图片。[插件包](https://github.com/2164312714-svg/astrbot_plugin_scdnimg_bed/releases/latest) |
| [New-API 报表](https://github.com/2164312714-svg/astrbot_plugin_newapi_report) | AstrBot 每小时把请求趋势、模型用量排行和服务器状态汇成一张图，发到指定群聊。[插件包](https://github.com/2164312714-svg/astrbot_plugin_newapi_report/releases/latest) |
| [AstrBot × Hermes](https://github.com/2164312714-svg/my-hermes-spq) | 让 AstrBot 处理群里的日常对话，需要多步操作的任务交给 Hermes Agent。 |
| [运势占卜屋](https://github.com/2164312714-svg/astrbot_plugin_fortune) | 用 `/日签` 生成一张今日海报，或用 `/月历` 看整月记录。还有签到、塔罗和群主题皮肤。 |
| [Clove Badge](https://github.com/2164312714-svg/clove-badge) | 把雪花、星光和闪动的光标装进一张 SVG。点击页尾徽章就能查看嵌入代码。 |

<details>
<summary>我关注的 Fork 与上游项目</summary>

- [OneBot 工具箱](https://github.com/2164312714-svg/astrbot_plugin_onebot_toolkit) · 给 AstrBot 的模型接入 OneBot 协议工具。[上游](https://github.com/landamao/astrbot_plugin_onebot_toolkit)
- [Hermes QQ 适配器](https://github.com/2164312714-svg/hermes-qq-onebot) · 通过 OneBot 把 Hermes Agent 接到 QQ。[上游](https://github.com/landamao/hermes-qq-onebot)
- [New API Dashboard](https://github.com/2164312714-svg/new-api-dashboard) · 在独立页面查看 New API 用量。[上游](https://github.com/landamao/new-api-dashboard)

</details>

[浏览全部公开仓库 →](https://github.com/2164312714-svg?tab=repositories)

<a id="stack"></a>

## 技术栈与工具

我用 Rust 写服务，拿 Python 做机器人插件，也用 TypeScript 开发前端。下面是项目里用过和正在探索的工具。

**编程与脚本**

<p align="center">
<img src="assets/icons/rust.svg" alt="Rust" title="Rust" width="82" height="72" />
<img src="assets/icons/python.svg" alt="Python" title="Python" width="82" height="72" />
<img src="assets/icons/typescript.svg" alt="TypeScript" title="TypeScript" width="82" height="72" />
<img src="assets/icons/javascript.svg" alt="JavaScript" title="JavaScript" width="82" height="72" />
<img src="assets/icons/go.svg" alt="Go" title="Go" width="82" height="72" />
<img src="assets/icons/kotlin.svg" alt="Kotlin" title="Kotlin" width="82" height="72" />
<img src="assets/icons/java.svg" alt="Java" title="Java" width="82" height="72" />
<img src="assets/icons/bash.svg" alt="Bash" title="Bash" width="82" height="72" />
<img src="assets/icons/powershell.svg" alt="PowerShell" title="PowerShell" width="82" height="72" />
</p>

**后端与数据**

<p align="center">
<img src="assets/icons/axum-tile.svg" alt="Axum" title="Axum" width="82" height="72" />
<img src="assets/icons/tokio.svg" alt="Tokio" title="Tokio" width="82" height="72" />
<img src="assets/icons/nodejs.svg" alt="Node.js" title="Node.js" width="82" height="72" />
<img src="assets/icons/graphql-tile.svg" alt="GraphQL" title="GraphQL" width="82" height="72" />
<img src="assets/icons/postgres.svg" alt="PostgreSQL" title="PostgreSQL" width="82" height="72" />
<img src="assets/icons/mysql-tile.svg" alt="MySQL" title="MySQL" width="82" height="72" />
<img src="assets/icons/sqlite.svg" alt="SQLite" title="SQLite" width="82" height="72" />
<img src="assets/icons/redis.svg" alt="Redis" title="Redis" width="82" height="72" />
<img src="assets/icons/postman-tile.svg" alt="Postman" title="Postman" width="82" height="72" />
</p>

**前端与桌面**

<p align="center">
<img src="assets/icons/vue.svg" alt="Vue" title="Vue" width="82" height="72" />
<img src="assets/icons/react.svg" alt="React" title="React" width="82" height="72" />
<img src="assets/icons/leptos-tile.svg" alt="Leptos" title="Leptos" width="82" height="72" />
<img src="assets/icons/tauri.svg" alt="Tauri" title="Tauri" width="82" height="72" />
<img src="assets/icons/vite.svg" alt="Vite" title="Vite" width="82" height="72" />
<img src="assets/icons/html.svg" alt="HTML" title="HTML" width="82" height="72" />
<img src="assets/icons/css.svg" alt="CSS" title="CSS" width="82" height="72" />
<img src="assets/icons/tailwind.svg" alt="Tailwind CSS" title="Tailwind CSS" width="82" height="72" />
<img src="assets/icons/sass-tile.svg" alt="Sass" title="Sass" width="82" height="72" />
</p>

**AI 与机器人**

<p align="center">
<img src="assets/icons/astrbot-tile.svg" alt="AstrBot" title="AstrBot" width="82" height="72" />
<img src="assets/icons/chatgpt.svg" alt="ChatGPT" title="ChatGPT" width="82" height="72" />
<img src="assets/icons/claude.svg" alt="Claude" title="Claude" width="82" height="72" />
<img src="assets/icons/gemini.svg" alt="Gemini" title="Gemini" width="82" height="72" />
<img src="assets/icons/ollama.svg" alt="Ollama" title="Ollama" width="82" height="72" />
<img src="assets/icons/mcp.svg" alt="MCP" title="MCP" width="82" height="72" />
<img src="assets/icons/langchain.svg" alt="LangChain" title="LangChain" width="82" height="72" />
<img src="assets/icons/github-copilot-tile.svg" alt="GitHub Copilot" title="GitHub Copilot" width="82" height="72" />
<img src="assets/icons/cursor-tile.svg" alt="Cursor" title="Cursor" width="82" height="72" />
</p>

**部署与监控**

<p align="center">
<img src="assets/icons/linux.svg" alt="Linux" title="Linux" width="82" height="72" />
<img src="assets/icons/windows.svg" alt="Windows" title="Windows" width="82" height="72" />
<img src="assets/icons/docker.svg" alt="Docker" title="Docker" width="82" height="72" />
<img src="assets/icons/nginx.svg" alt="Nginx" title="Nginx" width="82" height="72" />
<img src="assets/icons/caddy.svg" alt="Caddy" title="Caddy" width="82" height="72" />
<img src="assets/icons/cloudflare.svg" alt="Cloudflare" title="Cloudflare" width="82" height="72" />
<img src="assets/icons/github-actions-tile.svg" alt="GitHub Actions" title="GitHub Actions" width="82" height="72" />
<img src="assets/icons/prometheus-tile.svg" alt="Prometheus" title="Prometheus" width="82" height="72" />
<img src="assets/icons/grafana-tile.svg" alt="Grafana" title="Grafana" width="82" height="72" />
</p>

**开发与测试**

<p align="center">
<img src="assets/icons/git.svg" alt="Git" title="Git" width="82" height="72" />
<img src="assets/icons/github.svg" alt="GitHub" title="GitHub" width="82" height="72" />
<img src="assets/icons/vscode.svg" alt="Visual Studio Code" title="Visual Studio Code" width="82" height="72" />
<img src="assets/icons/vim.svg" alt="Vim" title="Vim" width="82" height="72" />
<img src="assets/icons/npm.svg" alt="npm" title="npm" width="82" height="72" />
<img src="assets/icons/pnpm.svg" alt="pnpm" title="pnpm" width="82" height="72" />
<img src="assets/icons/playwright.svg" alt="Playwright" title="Playwright" width="82" height="72" />
<img src="assets/icons/chrome.svg" alt="Google Chrome" title="Google Chrome" width="82" height="72" />
<img src="assets/icons/edge.svg" alt="Microsoft Edge" title="Microsoft Edge" width="82" height="72" />
</p>

<a id="activity"></a>

<p align="center">
  <img src="assets/stats-wave.gif" width="784" alt="GitHub Stats · 贡献记录" />
</p>

<p align="center">
  <img src="assets/overview.svg" width="388" alt="贡献总数、活跃天数与单日最高贡献数" />
  <img src="assets/weekdays.svg" width="388" alt="一周内各日的贡献分布" />
</p>
<p align="center">
  <picture>
    <source media="(max-width: 680px)" srcset="assets/months-mobile.svg" />
    <img src="assets/months.svg" width="784" alt="按月汇总的 GitHub 贡献量" />
  </picture>
</p>

<p align="center">公开贡献日历快照 · <a href="https://github.com/2164312714-svg#js-contribution-activity-description">查看实时记录 ↗</a></p>

<a id="contact"></a>

## 找我聊聊

欢迎聊 Rust、AstrBot 和浏览器扩展。反馈插件问题时，带上插件版本、复现步骤和报错信息会很有帮助。可以在项目仓库提 Issue，也可以[给我发邮件](mailto:2164312714@qq.com)。

<p align="center">
  <a href="https://github.com/2164312714-svg/clove-badge"><img src="assets/clove-badge.svg" width="660" alt="Clove 的雪夜动态徽章 · 查看嵌入代码" /></a>
</p>

<p align="center">
  <a href="https://github.com/2164312714-svg">@2164312714-svg</a> · <a href="mailto:2164312714@qq.com">2164312714@qq.com</a> · <a href="https://github.com/2164312714-svg/2164312714-svg/blob/main/LICENSE">原创内容 MITNC-1.0</a> · <a href="https://github.com/2164312714-svg/2164312714-svg/blob/main/assets/icons/SOURCES.md">图标来源与第三方许可</a>
</p>
