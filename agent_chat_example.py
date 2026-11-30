from openai import OpenAI
import json
from tools import web_search, web_fetch

# 1. 配置你的大模型 API (请替换成你自己的 DeepSeek API Key)
client = OpenAI(
    api_key="sk-填你自己的API_KEY",  
    base_url="https://api.deepseek.com/v1" 
)

SYSTEM_PROMPT = """
你是一个智能助手（Agent）。你可以使用以下工具：
1. 搜索网页：{"action": "search", "query": "搜索词"}
2. 抓取网页：{"action": "fetch", "url": "网页链接"}

请根据用户的问题，决定是否需要调用工具。
- 如果你需要最新信息，请只输出 JSON 格式调用 search。
- 如果用户给了你 URL，请只输出 JSON 调用 fetch。
- 如果你已经知道答案或者拿到了工具返回的结果，直接输出最终的自然语言回答（不要带 JSON）。

请务必严格按照要求的 JSON 格式输出工具调用指令！
"""

def run_agent():
    print("🤖 最小形态 Agent 已启动！输入 'quit' 退出。")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        user_input = input("\n你: ")
        if user_input.lower() in ['quit', 'exit']:
            print("再见！")
            break
        
        messages.append({"role": "user", "content": user_input})

        # 内层循环：允许 Agent 连续思考/调用多次工具，直到得出结论
        while True:
            try:
                response = client.chat.completions.create(
                    model="deepseek-chat",
                    messages=messages,
                    temperature=0.1
                )
                reply = response.choices[0].message.content
                # print(f"[Agent 思考] {reply}") # 取消注释可以看到 Agent 的原始思考过程
            except Exception as e:
                print(f"❌ 调用大模型失败，请检查 API Key 或网络: {e}")
                break

            # 判断 Agent 是否要调用搜索
            if '"action": "search"' in reply or "'action': 'search'" in reply:
                try:
                    # 提取 JSON 里的搜索词
                    query = json.loads(reply[reply.find('{'):reply.rfind('}')+1]).get("query")
                    search_results = web_search(query)
                    
                    # 把结果喂回给大模型
                    messages.append({"role": "assistant", "content": reply})
                    messages.append({"role": "user", "content": f"搜索工具返回结果如下：{json.dumps(search_results, ensure_ascii=False)}。请根据这些结果，决定是直接回答我，还是抓取某个链接的详细内容。"})
                    continue # 让 Agent 继续思考
                except Exception as e:
                    print(f"❌ 解析搜索指令失败: {e}")
                    break

            # 判断 Agent 是否要调用网页抓取
            elif '"action": "fetch"' in reply or "'action': 'fetch'" in reply:
                try:
                    url = json.loads(reply[reply.find('{'):reply.rfind('}')+1]).get("url")
                    page_content = web_fetch(url)
                    
                    messages.append({"role": "assistant", "content": reply})
                    messages.append({"role": "user", "content": f"网页抓取工具返回内容如下：{page_content}。请根据网页内容回答我最初的问题。"})
                    continue # 让 Agent 继续思考
                except Exception as e:
                    print(f"❌ 解析抓取指令失败: {e}")
                    break

            # 如果没有调用工具，说明大模型给出了最终回答
            else:
                print(f"\n🤖 Agent: {reply}")
                messages.append({"role": "assistant", "content": reply})
                break # 跳出内层循环，等待用户下一次输入

if __name__ == "__main__":
    run_agent()
    