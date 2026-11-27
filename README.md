# deepseek-chat-app — DeepSeek 聊天应用（学习档案）

 early LLM 应用练习项目，**已停止维护**，仅作学习轨迹存档。

- **技术栈**：Flask 3 + requests + python-dotenv + gunicorn；后端 app factory + blueprint 分层，前端为单页 HTML/CSS/JS。
- **功能**：通过 `DEEPSEEK_API_KEY` 环境变量调用 DeepSeek Chat Completions API，支持在 chat / reasoner / flash / pro 模型间切换。
- **状态**：需自备 `DEEPSEEK_API_KEY`（`.env`，已 gitignore）；无自动化测试。
