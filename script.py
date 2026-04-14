from bs4 import BeautifulSoup
import json
import os

def parse_bookmarks(file_path):
    if not os.path.exists(file_path):
        print(f"❌ 错误：找不到文件 {file_path}")
        return []

    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')
    
    bookmarks = []
    # 直接查找所有 <a> 标签
    for link in soup.find_all('a'):
        url = link.get('href')
        title = link.get_text(strip=True) or "无标题"
        
        # 安全地寻找文件夹名称
        folder = "Root"
        # 寻找最近的父级 <dl> 之前的 <h3> 标签
        parent_dl = link.find_parent('dl')
        if parent_dl:
            prev_h3 = parent_dl.find_previous_sibling('h3')
            if prev_h3:
                folder = prev_h3.get_text(strip=True)
            
        bookmarks.append({
            "title": title,
            "url": url,
            "category": folder
        })
    return bookmarks

# 初始化目录
os.makedirs("raw", exist_ok=True)
os.makedirs("wiki", exist_ok=True)

# 执行解析
data = parse_bookmarks("bookmarks.html")
if data:
    with open("raw/source_list.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ 解析成功！共提取 {len(data)} 条书签，已存入 raw/source_list.json")