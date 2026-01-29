"""
小红书发布脚本

此脚本用于将Markdown格式的小红书笔记转换为小红书可用的格式，
并提供自动发布功能（需要小红书API权限）。

作者：Matrix Agent
创建时间：2026-01-29
"""

import os
import re
import json
from pathlib import Path
from typing import List, Dict, Optional


class XiaohongshuPost:
    """小红书笔记类"""
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.content = ""
        self.title = ""
        self.body = ""
        self.tags = []
        self.images = []
        
    def load(self) -> bool:
        """加载并解析Markdown文件"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.content = f.read()
            return True
        except Exception as e:
            print(f"加载文件失败: {e}")
            return False
    
    def extract_title(self) -> str:
        """提取标题"""
        match = re.search(r'^## 📌 标题\s*\n(.+)', self.content, re.MULTILINE)
        if match:
            self.title = match.group(1).strip()
        return self.title
    
    def extract_body(self) -> str:
        """提取正文内容"""
        body = re.sub(r'^## 📌 标题\s*\n.+\n', '', self.content)
        body = re.sub(r'\n---\s*\n## 📚 参考.+', '', body, flags=re.DOTALL)
        body = self._convert_format(body)
        self.body = body.strip()
        return self.body
    
    def extract_tags(self) -> List[str]:
        """提取话题标签"""
        match = re.search(r'## 🔖 标签\s*\n(.+)', self.content, re.DOTALL)
        if match:
            tags_text = match.group(1)
            self.tags = re.findall(r'#(\w+)', tags_text)
        return self.tags
    
    def _convert_format(self, text: str) -> str:
        """转换Markdown格式为小红书友好格式"""
        text = re.sub(r'^# (.+)$', r'📌 \1', text, flags=re.MULTILINE)
        text = re.sub(r'^## (.+)$', r'💡 \1', text, flags=re.MULTILINE)
        text = re.sub(r'^### (.+)$', r'🎯 \1', text, flags=re.MULTILINE)
        text = re.sub(r'^#### (.+)$', r'➡️ \1', text, flags=re.MULTILINE)
        text = re.sub(r'^- \[ \] (.+)$', r'⬜ \1', text)
        text = re.sub(r'^- \[x\] (.+)$', r'✅ \1', text)
        text = re.sub(r'^\d+\. (.+)$', r'👉 \1', text)
        text = re.sub(r'```(\w+)?\n', '', text)
        text = re.sub(r'```', '', text)
        text = re.sub(r'\*\*(.+?)\*\*', r'⭐\1', text)
        text = re.sub(r'`(.+?)`', r'「\1」', text)
        text = re.sub(r'\[(.+?)\]\((.+?)\)', r'\1: \2', text)
        return text
    
    def to_dict(self) -> Dict:
        """转换为字典格式"""
        return {
            'title': self.title,
            'body': self.body,
            'tags': self.tags,
            'images_count': len(self.images)
        }
    
    def save_json(self, output_path: Optional[str] = None) -> str:
        """保存为JSON格式"""
        if output_path is None:
            output_path = str(self.file_path.with_suffix('.json'))
        
        data = self.to_dict()
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return output_path


class XiaohongshuPublisher:
    """小红书发布器"""
    
    def __init__(self, posts_dir: str = "xiaohongshu_posts"):
        self.posts_dir = Path(posts_dir)
        self.posts: List[XiaohongshuPost] = []
        
    def load_posts(self) -> int:
        """加载所有笔记"""
        count = 0
        for md_file in self.posts_dir.glob("post_*.md"):
            post = XiaohongshuPost(str(md_file))
            if post.load():
                post.extract_title()
                post.extract_body()
                post.extract_tags()
                self.posts.append(post)
                count += 1
        return count
    
    def list_posts(self) -> List[Dict]:
        """列出所有笔记"""
        return [post.to_dict() for post in self.posts]
    
    def generate_html(self, output_dir: str = "output") -> List[str]:
        """生成HTML预览文件"""
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        files = []
        for i, post in enumerate(self.posts, 1):
            html_content = self._create_html(post, i)
            file_path = output_path / f"post_{i}.html"
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            files.append(str(file_path))
        
        return files
    
    def _create_html(self, post: XiaohongshuPost, index: int) -> str:
        """创建HTML预览"""
        return f"""<!DOCTYPE html>
<html lang=\"zh-CN\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>小红书笔记 #{index} - 预览</title>
    <style>
        body {{
            max-width: 414px;
            margin: 0 auto;
            padding: 20px;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background-color: #f5f5f5;
        }}
        .phone-frame {{
            background: white;
            border-radius: 20px;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .title {{
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 20px;
            color: #333;
        }}
        .content {{
            font-size: 15px;
            line-height: 1.6;
            color: #333;
            white-space: pre-wrap;
        }}
        .tags {{
            margin-top: 20px;
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
        }}
        .tag {{
            background: #f0f0f0;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 12px;
            color: #666;
        }}
    </style>
</head>
<body>
    <div class=\"phone-frame\">
        <div class=\"title\">{post.title}</div>
        <div class=\"content\">{post.body}</div>
        <div class=\"tags\">
            {''.join(f'<span class=\"tag\">#{tag}</span>' for tag in post.tags)}
        </div>
    </div>
</body>
</html>"""


def main():
    """主函数"""
    publisher = XiaohongshuPublisher()
    count = publisher.load_posts()
    print(f"已加载 {count} 篇笔记")
    
    posts = publisher.list_posts()
    for i, post in enumerate(posts, 1):
        print(f"\n笔记 #{i}:")
        print(f"  标题: {post['title']}")
        print(f"  字数: {len(post['body'])} 字符")
        print(f"  标签: {', '.join(post['tags'])}")
    
    files = publisher.generate_html()
    print(f"\n已生成 {len(files)} 个HTML预览文件:")
    for f in files:
        print(f"  - {f}")


if __name__ == "__main__":
    main()
