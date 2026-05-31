# Deprecated Skills

These 9 skills have been **consolidated** into 2 new user-invocable skills:

| 旧 Skill | 新 Skill | 对应步骤 |
|---|---|---|
| `paper-research` | `paper-search` | Step 1 (路由 + outline 生成) |
| `paper-research-add-items` | `paper-search --refine` | Refine 模式 (补充 items) |
| `paper-research-add-fields` | `paper-search --refine` | Refine 模式 (补充 fields) |
| `paper-screen` | `paper-search` | Step 5 (默认启用质量过滤) |
| `paper-research-deep` | `paper-analyze` | Step 1 (深度抽取) |
| `paper-comparison` | `paper-analyze --mode compare` | Step 2.2 |
| `paper-landscape` | `paper-analyze --mode landscape` | Step 2.3 |
| `paper-report` | `paper-analyze --mode report` | Step 2.4 |
| `paper-note-sync` | `paper-analyze --mode all` (默认含 sync) | Step 2.1 + 2.5 |

## 为什么保留

1. **历史参考**：旧 skill 的 SKILL.md 包含具体实现细节，新 skill 继承了这些细节但做了重组
2. **脚本复用**：旧 skill 使用的 Python 脚本（`scripts/paper_screen.py` / `scripts/json_to_*.py` / `scripts/validate_*.py`）**全部保留**在 `scripts/` 目录下，新 skill 直接调用
3. **可恢复**：如果发现新 skill 缺失某个功能，可以从这里对照旧实现补齐

## 禁止直接调用

本目录下的 SKILL.md 已**不再有 symlink** 到 `~/.claude/skills/`，因此它们不会被用户通过 `/paper-research` 等命令触发。请一律使用 `/paper-search` 和 `/paper-analyze`。
