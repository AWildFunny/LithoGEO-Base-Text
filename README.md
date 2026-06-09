# LithoGEO-Base-Text

岩相古地理领域文本塔基座模型，基于 Qwen2.5-3B 在约 2.5 亿 token 领域语料上全参数持续预训练得到。

## 模型信息

- 架构：Qwen2ForCausalLM（3B 参数）
- 用途：LithoGEO-LLM 文本塔基座，可挂载知识增强问答 / 知识抽取 LoRA 适配器

## 下载后恢复权重

因 GitHub LFS 单文件 2 GiB 限制，权重以分片形式存放在 `weight_chunks/`。克隆后请执行：

```bash
python scripts/merge_weights.py
```

合并完成后，目录中将出现以下文件，可直接被 Transformers 加载：

- `model-00001-of-00003.safetensors`
- `model-00002-of-00003.safetensors`
- `model-00003-of-00003.safetensors`

## 加载示例

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_path = "."  # 本目录
tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
```
