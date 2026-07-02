import requests
import json
import sys

# 设置输出编码
sys.stdout.reconfigure(encoding='utf-8')

video_url = "https://www.bilibili.com/video/BV1mYPSzmEkV/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Referer": "https://www.bilibili.com/",
}

try:
    # 获取视频信息
    video_api = "https://api.bilibili.com/x/web-interface/view?bvid=BV1mYPSzmEkV"
    resp = requests.get(video_api, headers=headers, timeout=10)
    data = resp.json()
    
    if data.get("code") == 0:
        aid = data["data"]["aid"]
        title = data["data"]["title"]
        print(f"视频标题: {title}")
        print(f"视频AID: {aid}")
        print("-" * 50)
        
        # 获取评论
        comment_url = f"https://api.bilibili.com/x/v2/reply?type=1&oid={aid}&sort=2&pn=1&ps=20"
        comment_resp = requests.get(comment_url, headers=headers, timeout=10)
        comment_data = comment_resp.json()
        
        if comment_data.get("code") == 0:
            replies = comment_data["data"]["replies"]
            print(f"找到 {len(replies)} 条热门评论\n")
            
            for i, reply in enumerate(replies[:10], 1):
                uname = reply['member']['uname']
                message = reply['content']['message']
                like = reply['like']
                rcount = reply['rcount']
                print(f"评论 {i}:")
                print(f"  用户名: {uname}")
                print(f"  评论内容: {message}")
                print(f"  点赞数: {like}")
                print(f"  回复数: {rcount}")
                print()
        else:
            print(f"获取评论失败: {comment_data.get('message')}")
    else:
        print(f"获取视频信息失败: {data.get('message')}")

except Exception as e:
    print(f"发生错误: {e}")
