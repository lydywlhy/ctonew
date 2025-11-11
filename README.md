# 模型信息 (Model Information)

## 问题 (Question)
你是什么模型？

## 回答 (Answer)
我是 Claude，由 Anthropic 公司开发的 AI 助手。

## English
**Question:** What model are you?

**Answer:** I am Claude, an AI assistant developed by Anthropic.

### Running the script
```bash
python3 model_info.py
```
This will display the model information in both Chinese and English.

### Language selection
You can choose which language to display using the --lang flag. Options are zh, en, or both (default).

Examples:
```bash
# Chinese answer only
python3 model_info.py --lang zh

# English answer only
python3 model_info.py --lang en

# Bilingual output (default behavior)
python3 model_info.py --lang both
```
