---
name: deepseek-collab
description: >-
  Calls the official DeepSeek API via the local stdlib script
  <PROJECTS_DIR>\deepseek_collab\deepseek_ask.py for second-opinion
  review (review), task delegation (delegate), or two-AI debate (debate).
  Use when the user asks to consult/collaborate with DeepSeek, or propose it
  for critical plans, tricky bugs, or bulk Chinese text tasks.
---

# DeepSeek Collaboration Skill

Uses `<PROJECTS_DIR>\deepseek_collab\deepseek_ask.py` (official `https://api.deepseek.com`, reads `DEEPSEEK_API_KEY` from the user environment).

## When to Trigger (Hybrid Mode)
- **User asks explicitly** ("问问 DeepSeek", "让 DeepSeek 评审/互审/润色"): run immediately.
- **Agent proactively suggests**: for critical architectural decisions, stubborn bugs, or large Chinese drafting/summarization tasks, briefly suggest calling DeepSeek (or invoke once approved).

## Modes
- `review` (`deepseek-reasoner`): second-opinion critique on a plan, diff, or bug root cause.
- `delegate` (`deepseek-chat`): fast Chinese drafting, translation, summarization, or batch text work.
- `debate` (`deepseek-reasoner`): send my own proposed approach so DeepSeek can independently challenge blind spots and offer alternatives, then synthesize both views for the user.

## Usage
```powershell
python "<PROJECTS_DIR>\deepseek_collab\deepseek_ask.py" <review|delegate|debate> "<prompt>"
# Optional context files (UTF-8 text only; repeat --file as needed):
python "<PROJECTS_DIR>\deepseek_collab\deepseek_ask.py" review "检查这段代码的边界问题" --file path/to/file.py
```
If `python` is unavailable or hits the Store stub, try `py -3`. Use `--show-reasoning` only when the user wants DeepSeek's reasoning trace.

## Safety Rules
- Never ask the user to paste `DEEPSEEK_API_KEY` in chat or write it into any file.
- Never pass `.env`, credentials, tokens, private keys, or sensitive personal files via `--file` or prompt.
- Report DeepSeek's output clearly as DeepSeek's opinion alongside your own verification; never blindly accept unverified claims.
