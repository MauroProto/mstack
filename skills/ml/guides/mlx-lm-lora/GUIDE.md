---
name: mlx-lm-lora
description: Fine-tune a language model with LoRA or QLoRA on a Mac with Apple Silicon, using the `mlx_lm.lora` command of mlx-lm.
---

# LoRA on Apple Silicon with mlx-lm

`LORA.md` is the fine-tuning document of the mlx-lm library, copied whole. Read it for the commands, the data formats, and the memory settings.

- Check the flags against `mlx_lm.lora --help` of the installed version. The document belongs to one commit of the library.
- When memory runs out, the document gives the order to try: a quantized model, `--batch-size` from 4 down to 1 or 2, `--num-layers` from 16 down to 8 or 4, shorter examples, and `--grad-checkpoint`.
- Training downloads the model from the Hugging Face Hub. Uploading a fused model is a separate command (`mlx_lm.fuse --upload-repo`): run it only when the user asks.
