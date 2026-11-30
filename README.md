# 豆瓣电影Top250数据爬取与清洗项目

## 📌 项目简介
这是本人的数据爬虫与清洗课程期末作业。项目使用 Python 爬取了豆瓣电影 Top250 的部分数据，并使用 Pandas 进行了基础的数据清洗。

## 🛠️ 技术栈
- **语言**: Python 3.12
- **爬虫框架**: requests, BeautifulSoup4
- **数据处理**: pandas
- **开发环境**: AutoDL 云服务器 + VS Code Remote

## 📂 文件说明
- `spider.py`: 爬虫脚本，抓取电影名称、评分、引言，生成 `movies_raw.csv`。
- `clean_data.py`: 数据清洗脚本，去重、转换数据类型、筛选高分电影，生成清洗后的文件。
- `requirements.txt`: 项目依赖库列表。

## 🚀 如何运行
1. 安装依赖: `pip install -r requirements.txt`
2. 运行爬虫: `python spider.py`
3. 运行清洗: `python clean_data.py`

## 🤖 中期检查：最小形态 Agent
- `tools.py`: 实现了 `web_search` (注意：国内服务器调用可能会因网络超时自动降级) 和 `web_fetch` (完美运行)。
- `agent_chat_example.py`: 主程序。实现了带工具调用的命令行聊天，请在此文件中填入自己的 API Key 运行。
- *注意：真实的 `agent_chat.py` 包含个人密钥，已被加入 .gitignore 忽略。*
