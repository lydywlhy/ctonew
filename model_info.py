#!/usr/bin/env python3
"""
Simple script to answer the question: 你是什么模型 (What model are you?)
"""

def get_model_info():
    """Returns information about the model in Chinese."""
    return {
        "question": "你是什么模型",
        "answer": "我是 Claude，由 Anthropic 公司开发的 AI 助手。",
        "english_translation": "I am Claude, an AI assistant developed by Anthropic."
    }

def main():
    """Main function to display model information."""
    info = get_model_info()
    print("问题: {}".format(info["question"]))
    print("回答: {}".format(info["answer"]))
    print()
    print("English:")
    print("Question: What model are you?")
    print("Answer: {}".format(info["english_translation"]))

if __name__ == "__main__":
    main()
