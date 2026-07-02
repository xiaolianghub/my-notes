#!/usr/bin/env python3
"""
通用网页爬虫
功能：抓取网页标题、文本内容、链接、图片
"""

import requests
from bs4 import BeautifulSoup
import json
import os
import time
import re
from urllib.parse import urljoin, urlparse
from datetime import datetime

class WebCrawler:
    def __init__(self, base_url, max_pages=10):
        self.base_url = base_url
        self.max_pages = max_pages
        self.visited_urls = set()
        self.results = []
        
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        }
        
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def is_valid_url(self, url):
        """验证URL是否有效且属于同域名"""
        parsed = urlparse(url)
        base_parsed = urlparse(self.base_url)
        
        if not parsed.scheme in ['http', 'https']:
            return False
        if parsed.netloc != base_parsed.netloc:
            return False
        if '#' in url:
            return False
        
        return True
    
    def clean_text(self, text):
        """清理文本"""
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()
        return text
    
    def extract_links(self, soup, current_url):
        """提取页面中的所有链接"""
        links = []
        for a in soup.find_all('a', href=True):
            href = a['href']
            full_url = urljoin(current_url, href)
            if self.is_valid_url(full_url):
                links.append(full_url)
        return list(set(links))
    
    def extract_images(self, soup, current_url):
        """提取页面中的图片"""
        images = []
        for img in soup.find_all('img'):
            src = img.get('src') or img.get('data-src')
            if src:
                full_url = urljoin(current_url, src)
                images.append({
                    'url': full_url,
                    'alt': img.get('alt', ''),
                    'title': img.get('title', '')
                })
        return images
    
    def extract_page_data(self, url):
        """提取单个页面的数据"""
        try:
            print(f"正在爬取: {url}")
            
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            response.encoding = response.apparent_encoding or 'utf-8'
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            for script in soup(['script', 'style', 'nav', 'footer', 'header']):
                script.decompose()
            
            title = soup.title.string if soup.title else ''
            title = self.clean_text(title)
            
            h1 = soup.h1.string if soup.h1 else ''
            h1 = self.clean_text(h1)
            
            meta_desc = ''
            meta = soup.find('meta', attrs={'name': 'description'})
            if meta:
                meta_desc = meta.get('content', '')
            
            paragraphs = soup.find_all('p')
            content = ' '.join([self.clean_text(p.get_text()) for p in paragraphs if p.get_text().strip()])
            
            links = self.extract_links(soup, url)
            images = self.extract_images(soup, url)
            
            page_data = {
                'url': url,
                'title': title,
                'h1': h1,
                'meta_description': meta_desc,
                'content': content[:5000],
                'links': links,
                'images': images,
                'crawl_time': datetime.now().isoformat(),
                'status_code': response.status_code
            }
            
            self.visited_urls.add(url)
            self.results.append(page_data)
            
            time.sleep(1)
            
            return links
            
        except requests.RequestException as e:
            print(f"爬取失败 {url}: {e}")
            return []
    
    def crawl(self, start_url=None):
        """开始爬取"""
        if start_url is None:
            start_url = self.base_url
        
        urls_to_visit = [start_url]
        visited_count = 0
        
        while urls_to_visit and visited_count < self.max_pages:
            current_url = urls_to_visit.pop(0)
            
            if current_url in self.visited_urls:
                continue
            
            new_links = self.extract_page_data(current_url)
            visited_count += 1
            
            for link in new_links:
                if link not in self.visited_urls and link not in urls_to_visit:
                    urls_to_visit.append(link)
            
            print(f"已爬取 {visited_count}/{self.max_pages} 页, 待访问 {len(urls_to_visit)}")
        
        return self.results
    
    def save_results(self, filename=None):
        """保存结果到JSON文件"""
        if filename is None:
            domain = urlparse(self.base_url).netloc.replace('.', '_')
            filename = f"crawl_results_{domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        os.makedirs('crawl_output', exist_ok=True)
        filepath = os.path.join('crawl_output', filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({
                'base_url': self.base_url,
                'crawl_time': datetime.now().isoformat(),
                'total_pages': len(self.results),
                'results': self.results
            }, f, ensure_ascii=False, indent=2)
        
        print(f"\n结果已保存到: {filepath}")
        return filepath
    
    def save_to_txt(self, filename=None):
        """保存文本内容到TXT文件"""
        if filename is None:
            domain = urlparse(self.base_url).netloc.replace('.', '_')
            filename = f"crawl_content_{domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        os.makedirs('crawl_output', exist_ok=True)
        filepath = os.path.join('crawl_output', filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            for i, page in enumerate(self.results, 1):
                f.write(f"{'='*60}\n")
                f.write(f"页面 {i}: {page['url']}\n")
                f.write(f"{'='*60}\n")
                f.write(f"标题: {page['title']}\n\n")
                if page['content']:
                    f.write(f"内容:\n{page['content']}\n")
                f.write(f"\n链接数: {len(page['links'])}\n")
                f.write(f"图片数: {len(page['images'])}\n")
                f.write("\n\n")
        
        print(f"文本内容已保存到: {filepath}")
        return filepath


def main():
    print("=" * 50)
    print("         通用网页爬虫")
    print("=" * 50)
    
    url = input("\n请输入要爬取的网址: ").strip()
    
    if not url.startswith('http'):
        url = 'https://' + url
    
    try:
        max_pages = int(input("最大爬取页数 (默认10): ").strip() or "10")
    except ValueError:
        max_pages = 10
    
    print("\n开始爬取...\n")
    
    crawler = WebCrawler(url, max_pages)
    crawler.crawl()
    
    print(f"\n爬取完成! 共获取 {len(crawler.results)} 个页面")
    
    save_json = input("\n是否保存JSON格式结果? (y/n): ").lower().strip()
    if save_json == 'y' or not save_json:
        crawler.save_results()
    
    save_txt = input("是否保存文本格式结果? (y/n): ").lower().strip()
    if save_txt == 'y' or not save_txt:
        crawler.save_to_txt()
    
    print("\n爬取完成!")


if __name__ == '__main__':
    main()
