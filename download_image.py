import sys
print(f"Python version: {sys.version}")
print(f"Python path: {sys.executable}")

try:
    import requests
    print("requests imported successfully")
except ImportError as e:
    print(f"Failed to import requests: {e}")
    sys.exit(1)

try:
    from bs4 import BeautifulSoup
    print("BeautifulSoup imported successfully")
except ImportError as e:
    print(f"Failed to import BeautifulSoup: {e}")
    sys.exit(1)

import urllib.parse
import os
import re
import json

# 搜索查询
query = "美女 图片"
# 使用 Bing 搜索
url = f"https://www.bing.com/images/search?q={urllib.parse.quote(query)}"

# 设置请求头，模拟浏览器
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

try:
    # 发送请求
    print(f"正在访问: {url}")
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    print(f"请求成功，状态码: {response.status_code}")

    # 解析HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # 方法1: 查找所有 img 标签
    img_tags = soup.find_all("img")
    print(f"找到 {len(img_tags)} 个 img 标签")

    image_url = None
    for img in img_tags:
        src = img.get("src")
        # 检查 src 是否是有效的 URL (http/https 开头)
        if src and src.startswith("http"):
            # 排除 Google logo 等无关图片
            if "logo" not in src.lower() and "icon" not in src.lower():
                image_url = src
                break

    # 方法2: 如果方法1失败，尝试从 script 标签中查找图片 URL
    if not image_url:
        print("尝试从 script 标签中查找图片 URL...")
        scripts = soup.find_all("script")
        for script in scripts:
            if script.string:
                # 查找可能的图片 URL 模式
                matches = re.findall(r'"https?://[^"]+\.(?:jpg|jpeg|png|gif)', script.string)
                if matches:
                    image_url = matches[0]
                    break

    if image_url:
        print(f"找到图片 URL: {image_url}")

        # 下载图片
        image_response = requests.get(image_url, headers=headers, stream=True, timeout=10)
        image_response.raise_for_status()

        # 获取文件名
        filename = "美女图片.jpg"
        filepath = os.path.join(os.getcwd(), filename)

        # 保存图片
        with open(filepath, "wb") as f:
            for chunk in image_response.iter_content(chunk_size=8192):
                f.write(chunk)

        print(f"图片已下载到: {filepath}")
    else:
        print("未找到可下载的图片 URL")
        print("HTML 内容前 1000 字符:")
        print(response.text[:1000])

except requests.exceptions.RequestException as e:
    print(f"请求错误: {e}")
except Exception as e:
    print(f"发生错误: {e}")
