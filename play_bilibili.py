import requests
from bs4 import BeautifulSoup
import urllib.parse
import os
import sys
import re

# B站搜索URL
query = "秋芝2046"
url = f"https://search.bilibili.com/all?keyword={urllib.parse.quote(query)}"

# 设置请求头
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
}

try:
    print(f"正在访问: {url}")
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    print(f"请求成功，状态码: {response.status_code}")

    # 解析HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # 查找所有链接
    all_links = soup.find_all("a", href=True)
    print(f"找到 {len(all_links)} 个链接")
    
    # 查找视频链接
    video_links = []
    for link in all_links:
        href = link.get("href")
        # 查找B站视频链接
        if href and ("video" in href or "av" in href or "BV" in href):
            title = link.get_text(strip=True)
            if title and len(title) > 5:
                video_links.append((title, href))
                if len(video_links) >= 5:
                    break
    
    if video_links:
        # 获取第一个视频（最新视频）
        title, href = video_links[0]
        if not href.startswith("http"):
            href = "https:" + href if href.startswith("//") else "https://www.bilibili.com" + href
        
        print(f"找到最新视频: {title}")
        print(f"视频链接: {href}")
        
        # 在浏览器中打开视频
        os.system(f'start msedge "{href}"')
        print("已在Edge浏览器中打开视频")
    else:
        print("未找到视频链接")

except Exception as e:
    print(f"发生错误: {e}")
