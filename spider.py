import requests
from bs4 import BeautifulSoup
import time
import csv

def crawl_douban():
    # 1. 准备要爬取的网址（爬取前3页作为演示）
    urls = [f'https://movie.douban.com/top250?start={i*25}' for i in range(3)]
    
    # 2. 伪装成浏览器（极其重要）
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
    }

    movies_data = []

    for url in urls:
        print(f"正在爬取: {url}")
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            # 找到所有电影所在的区块
            items = soup.find_all('div', class_='item')
            
            for item in items:
                # 提取名称
                title = item.find('span', class_='title').text
                # 提取评分
                rating = item.find('span', class_='rating_num').text
                # 提取引言（有些电影没有引言，所以用 .get_text() 避免报错）
                quote_tag = item.find('span', class_='inq')
                quote = quote_tag.text if quote_tag else "无引言"
                
                movies_data.append([title, rating, quote])
                
        # 礼貌爬虫，每次请求后休息 2 秒，防封IP
        time.sleep(2)

    # 3. 将数据保存到 CSV 文件
    with open('movies_raw.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['电影名称', '评分', '引言']) # 表头
        writer.writerows(movies_data)
        
    print("爬取完成！数据已保存到 movies_raw.csv")

if __name__ == '__main__':
    crawl_douban()