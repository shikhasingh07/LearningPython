# MYGPT Notes

Har topic ke saamne apni language mein ek line likho. Pehle code chalao, phir yahan likho.

## Done (seekh liya)

| Topic | Code mein kahan | Meri language mein |
|---|---|---|
| Tokenization | `stoi`, `itos`, `encode`, `decode` | |
| Vocabulary | `chars`, `vocab_size` | |
| Tensors | `torch.tensor(...)` | |
| Train / Validation split | `train_data`, `val_data` | |
| Context length (`block_size`) | `block_size = 8` | |
| Next-token prediction | `x` aur `y` (y = x ek aage) | |
| Batching | `get_batch` | |
| Embeddings | `nn.Embedding(vocab_size, vocab_size)` | |
| Bigram Language Model | `BigramLanguageModel` | |
| Loss (cross entropy) | `F.cross_entropy` | |
| Sampling / Generation | `softmax`, `multinomial`, `generate` | |
| Gradient Descent / Backprop | `loss.backward()`, `optimizer.step()` | |
| Optimizer (AdamW) | `torch.optim.AdamW` | |
| Evaluation / Overfitting | `estimate_loss`, `eval()`, `no_grad` | |

## Next (aage aane wala)

| Topic | Kya hai (shuru mein ek line) | Meri language mein |
|---|---|---|
| Averaging trick (`xbow`) | Pichhle characters ka average | |
| Self-Attention | Har character pichhle characters dekhta hai | |
| Positional Encoding | Character kis jagah par hai | |
| Multi-Head Attention | Kai tarah se ek saath attention | |
| Feed-Forward Network | Attention ke baad sochne wali layer | |
| Residual Connections | Shortcut connection | |
| LayerNorm | Numbers ko stable rakhna | |
| Dropout | Ratta maarne se rokna | |
| Transformer Block | Upar ki sab cheezein ek saath | |

## Sawal jo mere mann mein aaye

-

## Galtiyan jo maine ki (taaki dobara na ho)

- `open('/input.txt')` mein shuru ka `/` laga diya tha, file nahi mili.
- `val_data = data[:n]` likha tha, `data[n:]` hona chahiye (validation alag rakhni hai).
- `y` ki slicing mein `+1` bhool gayi thi, x aur y ki lambai alag ho gayi.
- `get_batch` mein `return x, y` nahi likha tha.
- Model ka output ab `(logits, loss)` tuple hai, `out.shape` nahi chalega.
