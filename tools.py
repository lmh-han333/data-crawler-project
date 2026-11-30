from ddgs import DDGS
import requests
from bs4 import BeautifulSoup
import urllib.parse

def web_search(query, max_results=3):
    """多后端融合搜索：DuckDuckGo -> 国内必应爬虫兜底"""
    print(f"\n🔍 [工具调用] 正在搜索: {query}")
    results = []
    
    # 策略 1：尝试使用 DuckDuckGo (海外)
    try:
        with DDGS() as ddgs:
            ddgs_gen = ddgs.text(query, max_results=max_results, backend="duckduckgo")
            for r in ddgs_gen:
                results.append({'title': r['title'], 'link': r['href']})
        if results:
            print("✅ DuckDuckGo 搜索成功")
            return results
    except Exception as e:
        print(f"⚠️ DuckDuckGo 搜索失败 (网络受限)，尝试切换到国内必应...")

    # 策略 2：使用 requests 抓取国内必应 (cn.bing.com) - 终极兜底，国内必通！
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept-Language': 'zh-CN,zh;q=0.9'
        }
        url = f"https://cn.bing.com/search?q={urllib.parse.quote(query)}"
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        # 解析必应的搜索结果列表
        bing_results = soup.find_all('li', class_='b_algo')
        
        for r in bing_results[:max_results]:
            title_tag = r.find('h2')
            if title_tag and title_tag.find('a'):
                title = title_tag.get_text(strip=True)
                link = title_tag.find('a')['href']
                results.append({'title': title, 'link': link})
                
        if results:
            print("✅ 国内必应搜索成功 (兜底策略)")
            return results
    except Exception as e:
        print(f"⚠️ 国内必应搜索也失败了: {e}")

    print("❌ 所有搜索后端均失败，返回空结果")
    return [{"title": "当前网络无法进行实时搜索", "link": "无"}]

def web_fetch(url):
    # (保持你原来的代码不变，不用动)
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