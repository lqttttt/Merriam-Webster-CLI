# mw-dictionary

一个用于查询 Merriam‑Webster Collegiate Dictionary 的小型命令行工具（Python）。

主要功能

- 通过 Merriam‑Webster API 查询单词并在终端打印结构化、可读的释义列表。
- 从环境变量读取 API Key（避免把密钥写入代码）。

先决条件

- Python 3.7+
- requests 库
- 已申请 Merriam‑Webster API key（不要把它提交到仓库）

安装

1. 克隆或复制本仓库到本地：

   git clone https://github.com/your-github-username/mw-dictionary.git
   cd mw-dictionary

2. 安装依赖（如果未创建 requirements.txt，可直接安装 requests）：

   pip install requests

设置 API key（非常重要）

程序会从名为 `MW_API_KEY` 的环境变量读取 Merriam‑Webster API Key。请不要把真实的 API key 写入代码或提交到仓库。

- 在 PowerShell（临时，仅当前会话）：

  $env:MW_API_KEY = "YOUR_MW_API_KEY_HERE"

  然后运行：

  python dictionary.py test

- 在 PowerShell（永久，系统/用户环境变量）：

  setx MW_API_KEY "YOUR_MW_API_KEY_HERE"

  注意：setx 修改后在当前已打开的 shell 中不可见，需要打开新的终端窗口才能生效。

- 在 macOS / Linux（临时）：

  export MW_API_KEY="YOUR_MW_API_KEY_HERE"

用法

- 以命令行参数查询单词（示例）：

  python dictionary.py test

- 交互式模式：直接运行不带参数的脚本，会进入提示循环：

  python dictionary.py

  然后按提示输入单词，输入 `exit` 退出。

输出格式

程序已美化输出，包含查询头部、每条词条的分隔线、Entry 编号与 Definitions 标签，便于快速阅读多个词条与释义。

安全和最佳实践

- 切勿把 API key 或包含凭据的文件（例如 `.env`）提交到版本控制。请把此类文件加入 `.gitignore`。
- 如果不小心把密钥提交到 Git 历史，请立即在 Merriam‑Webster 控制台撤销/旋转该 key，并使用工具（如 BFG 或 git filter-repo）从历史中移除敏感数据。

建议的 .gitignore 条目（示例）

```
__pycache__/
*.pyc
.venv/
venv/
.env
.idea/
.vscode/
```

将仓库推送到 GitHub（简要提示）

- 使用 gh（GitHub CLI，推荐）可以一条命令创建并推送仓库：

  gh repo create your-github-username/mw-dictionary --public --source=. --remote=origin --push

- 或者在 GitHub 网站上创建仓库，然后把本地仓库的 origin 指向远程并推送：

  git init
  git add .
  git commit -m "Initial commit"
  git branch -M main
  git remote add origin https://github.com/your-github-username/mw-dictionary.git
  git push -u origin main

示例 README、贡献与许可证

欢迎添加更详细的使用说明、单元测试或贡献指南。默认可采用 MIT 许可证或其他你偏好的开源许可证。

License

MIT
