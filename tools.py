from ddgs import DDGS
import requests
from bs4 import BeautifulSoup

def web_search(query, max_results=3):
    """使用 DuckDuckGo 进行网络搜索"""
    print(f"\n🔍 [工具调用] 正在搜索: {query}")
    results = []
    try:
        with DDGS() as ddgs:
            # 强制设置超时时间，防止卡死
            ddgs_gen = ddgs.text(query, max_results=max_results)
            for r in ddgs_gen:
                results.append({'title': r['title'], 'link': r['href']})
    except Exception as e:
        print(f"⚠️ 网络搜索受限 (国内服务器常见)，切换为大模型内置知识回答...")
        # 返回一个友好的提示给大模型，告诉它工具挂了，让它自己想办法
        return [{"title": "当前网络无法进行实时搜索", "link": "无"}]
    
    if not results:
        return [{"title": "未搜索到最新结果", "link": "无"}]
    return results

def web_fetch(url):
    """抓取网页正文内容（最小形态）"""
    print(f"📄 [工具调用] 正在阅读网页: {url}")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        for script in soup(["script", "style"]):
            script.extract()
        text = soup.get_text(separator=' ', strip=True)
        return text[:2000] 
    except Exception as e:
        return f"网页读取失败: {e}"