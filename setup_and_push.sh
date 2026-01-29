#!/bin/bash

# 公众号转小红书项目 - GitHub同步脚本
# 此脚本用于初始化Git仓库并同步到GitHub

set -e

REPO_NAME="wechat-to-xiaohongshu-ai-era"
REPO_DESCRIPTION="Convert WeChat public article to Xiaohongshu posts - AI时代软件工程师生存指南"
GITHUB_USERNAME="BarrySong"

# 检查Git安装
if ! command -v git &> /dev/null; then
    echo "❌ Git未安装，请先安装Git"
    exit 1
fi

# 初始化Git仓库
if [ ! -d ".git" ]; then
    git init
    git branch -M main
    echo "✅ Git仓库初始化完成"
fi

# 配置用户信息
git config user.name "Matrix Agent"
git config user.email "agent@matrix.ai"

# 添加文件
git add -A
git commit -m "✨ Initial commit: 公众号转小红书项目初始化"

echo ""
echo "================================"
echo "  公众号转小红书 - GitHub同步工具"
echo "================================"
echo ""
echo "📂 项目结构:"
echo "  📄 README.md           - 项目说明文档"
echo "  📄 publish_guide.md    - 发布指南"
echo "  📄 post_1_*.md         - 小红书笔记 #1"
echo "  📄 post_2_*.md         - 小红书笔记 #2"
echo "  📄 post_3_*.md         - 小红书笔记 #3"
echo "  📄 publish_script.py   - 自动化发布脚本"
echo "  📄 setup_and_push.sh   - Git同步脚本"
echo ""
echo "🔗 下一步操作:"
echo "1. 在GitHub创建仓库: https://github.com/new"
echo "2. 仓库名: $REPO_NAME"
echo "3. 执行: git remote add origin https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
echo "4. 执行: git push -u origin main"
echo ""
echo "✅ 项目已准备就绪！"
