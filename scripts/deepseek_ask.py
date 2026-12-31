#!/usr/bin/env python3
"""Minimal CLI bridge to the official DeepSeek API (stdlib only)."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

API_URL = "https://api.deepseek.com/chat/completions"

MODES = {
    "review": (
        "deepseek-reasoner",
        "你是一名严谨的高级工程评审员。针对给定的方案、代码或问题，指出漏洞、边界条件、隐藏风险和更简做法；直接给结论与修改建议，避免客套。",
    ),
    "delegate": (
        "deepseek-chat",
        "你是一名高效执行助手。用简洁、准确的中文直接完成写作、总结、翻译或文本处理任务，不要多余寒暄。",
    ),
    "debate": (
        "deepseek-reasoner",
        "你正在与另一名 AI 助手协作互审。请独立审视对方给出的方案：先指出最有力的反对意见或盲点，再给出你的替代/改进方案，最后列出必须由人类拍板的关键权衡。",
    ),
}


def build_payload(mode: str, prompt: str, files: list[Path]) -> dict:
    model, system_prompt = MODES[mode]
    parts = [prompt.strip()] if prompt.strip() else []
    for path in files:
        content = path.read_text(encoding="utf-8", errors="replace")
        parts.append(f"\n--- 文件: {path.name} ---\n{content}")
    user_content = "\n".join(parts).strip()
    if not user_content:
        raise ValueError("提示词为空：请提供问题文本、stdin 或 --file。")
    return {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        "stream": False,
    }


def call_deepseek(payload: dict, timeout: int) -> dict:
    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "未检测到环境变量 DEEPSEEK_API_KEY。"
            "请在 Windows 用户环境变量中配置后再运行。"
        )
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"DeepSeek API 返回 HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"网络请求失败: {exc.reason}") from exc


def main(argv: list[str] | None = None) -> int:
    # 避免 Windows 默认 GBK 控制台输出中文时抛 UnicodeEncodeError
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="调用 DeepSeek 官方 API（review / delegate / debate）。"
    )
    parser.add_argument("mode", choices=sorted(MODES), help="协作模式")
    parser.add_argument("prompt", nargs="?", default="", help="提问内容（留空时从 stdin 读取）")
    parser.add_argument(
        "--file",
        dest="files",
        action="append",
        default=[],
        help="附加的 UTF-8 文本文件路径（可重复传参；请勿传含密钥或隐私的文件）",
    )
    parser.add_argument("--timeout", type=int, default=120, help="请求超时秒数（默认 120）")
    parser.add_argument("--show-reasoning", action="store_true", help="同时输出推理过程（如有）")
    parser.add_argument("--dry-run", action="store_true", help="仅检查请求参数，不联网、不读密钥")
    args = parser.parse_args(argv)

    prompt = args.prompt
    if not prompt and not sys.stdin.isatty():
        prompt = sys.stdin.read()

    try:
        payload = build_payload(args.mode, prompt, [Path(p) for p in args.files])
        if args.dry_run:
            summary = {
                "url": API_URL,
                "mode": args.mode,
                "model": payload["model"],
                "file_count": len(args.files),
                "prompt_chars": len(payload["messages"][1]["content"]),
            }
            print(json.dumps(summary, ensure_ascii=False, indent=2))
            return 0

        data = call_deepseek(payload, args.timeout)
        message = data["choices"][0]["message"]
        if args.show_reasoning and message.get("reasoning_content"):
            print("## DeepSeek 推理过程\n")
            print(message["reasoning_content"].strip())
            print("\n## DeepSeek 结论\n")
        print((message.get("content") or "").strip())
        return 0
    except Exception as exc:
        print(f"错误: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

