import requests
from bs4 import BeautifulSoup

url = "https://www.baidu.com"
response = requests.get(url)
response.encoding = 'utf-8' # 防止中文乱码
print(response.status_code) # 打印状态码，200 就是成功
print(response.text[:100]) # 打印前100个字符看看