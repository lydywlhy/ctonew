#!/usr/bin/env python3
"""
Simple script to answer the question: 你是什么模型 (What model are you?)
"""

import argparse
from typing import Dict


def get_model_info() -> Dict[str, str]:
    """Returns information about the model in Chinese and English."""
    return {
        "question": "你是什么模型",
        "answer": "我是 Claude，由 Anthropic 公司开发的 AI 助手。",
        "english_translation": "I am Claude, an AI assistant developed by Anthropic.",
    }


def render_output(info: Dict[str, str], lang: str) -> None:
    """Render output in the selected language: zh, en, or both.

    - zh: only the Chinese answer
    - en: only the English answer
    - both: bilingual output matching the original formatting
    """
    if lang == "zh":
        print(info["answer"])  # Chinese answer only
    elif lang == "en":
        print(info["english_translation"])  # English answer only
    else:
        # Preserve original bilingual formatting
        print("问题: {}".format(info["question"]))
        print("回答: {}".format(info["answer"]))
        print()
        print("English:")
        print("Question: What model are you?")
        print("Answer: {}".format(info["english_translation"]))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Simple script to answer the question: 你是什么模型 (What model are you?)"
        ),
        epilog=(
            "Examples:\n"
            "  python3 model_info.py --lang zh   # Chinese answer only\n"
            "  python3 model_info.py --lang en   # English answer only\n"
            "  python3 model_info.py --lang both # Bilingual (default)\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--lang",
        choices=["zh", "en", "both"],
        default="both",
        help=(
            "Which language to display: zh (Chinese), en (English), or both (default)"
        ),
    )
    return parser


def main(argv=None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    info = get_model_info()
    render_output(info, args.lang)


if __name__ == "__main__":
    main()
