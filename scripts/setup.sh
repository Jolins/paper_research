#!/usr/bin/env bash
# claude_research 安装脚本
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

echo "=== claude_research 安装 ==="
echo "工程目录: $PROJECT_DIR"

# 安装 Python 依赖
echo ""
echo "1. 安装 Python 依赖..."
pip3 install pyyaml

# 安装 skills 到 Codex/Claude skills 目录
echo ""
echo "2. 安装 skills..."
SKILL_NAMES=("paper-search" "paper-analyze")
SKILLS_DIRS=("$HOME/.codex/skills" "$HOME/.claude/skills")

for skills_dir in "${SKILLS_DIRS[@]}"; do
    mkdir -p "$skills_dir"
    rm -rf "$skills_dir/_deprecated"
    echo "  -> $skills_dir"
    for skill_name in "${SKILL_NAMES[@]}"; do
        skill_dir="$PROJECT_DIR/skills/$skill_name"
        target="$skills_dir/$skill_name"
        if [ -e "$target" ] || [ -L "$target" ]; then
            rm -rf "$target"
        fi
        ln -s "$skill_dir" "$target"
        echo "     - $skill_name"
    done
done

# 安装 agents 到 ~/.claude/agents/
echo ""
echo "3. 安装 agents..."
AGENTS_DIR="$HOME/.claude/agents"
mkdir -p "$AGENTS_DIR/web-search-modules"

cp "$PROJECT_DIR/agents/paper-search-agent.md" "$AGENTS_DIR/"
echo "  -> paper-search-agent.md"

for module in "$PROJECT_DIR"/agents/web-search-modules/*.md; do
    module_name=$(basename "$module")
    cp "$module" "$AGENTS_DIR/web-search-modules/"
    echo "  -> web-search-modules/$module_name"
done

# 初始化运行态目录
echo ""
echo "4. 初始化目录..."
mkdir -p "$PROJECT_DIR"/{runs,knowledge/{Papers,Knowledge,Maps,Inventory}}
echo "  -> runs/"
echo "  -> knowledge/{Papers,Knowledge,Maps,Inventory}"

echo ""
echo "=== 安装完成 ==="
echo ""
echo "可用命令:"
echo "  /paper-search <研究问题>              检索 + 过滤"
echo "  /paper-search --refine <run_id>       补充现有 run"
echo "  /paper-analyze [run_id]               深度抽取 + 默认分析"
echo "  /paper-analyze [run_id] --mode all    完整分析"
