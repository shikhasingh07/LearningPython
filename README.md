# AI/ML Journey

Python se shuru karke AI/ML aur GPT tak seekhne ka mera safar. Har folder ek topic hai.

## Folders

| Folder | Kya hai |
|---|---|
| [00-python-basics](00-python-basics) | Python basics: variables, lists/dicts, functions, classes |
| [MYGPT](MYGPT) | GPT ko scratch se banana, Andrej Karpathy ke "Let's build GPT: from scratch, in code, spelled out" video ko follow karke |

## MYGPT

Tiny Shakespeare dataset par character-level GPT.

**Ab tak ho gaya:**
- Tokenizer (`encode` / `decode`)
- Train / validation split
- Batching (`get_batch`)
- Bigram Language Model (PyTorch)
- Loss, training loop, text generation
- `estimate_loss` (train aur val loss)

**Aage:** self-attention, multi-head attention, transformer block.

Notes: [MYGPT/notes.md](MYGPT/notes.md)

## Run kaise karein

```bash
# virtual environment activate karo
source .venv/bin/activate

# PyTorch install (ek baar)
pip install torch numpy

# MYGPT chalao
cd MYGPT
python MYGPT.py
```

`MYGPT/input.txt` (dataset) is folder mein pehle se hai. Wapas download karni ho toh:

```bash
curl -o MYGPT/input.txt https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
```
