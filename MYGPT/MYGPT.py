import torch
import torch.nn as nn
from torch.nn import functional as F

# reading my data set 
with open('input.txt' , 'r' , encoding='utf-8') as f:
    txt = f.read()

# sorting & puting in map -> why because set ka koi order nahi hota hai 
chars = sorted(list(set(txt)))
vocab_size = len(chars)

# mapping 
stoi = {ch : i for i,ch in enumerate(chars)}
itos = { i : ch for i,ch in enumerate(chars)}
encode = lambda s: [stoi[c] for c in s]
decode = lambda l: ''.join([itos[i] for i in l])

# from pytorch
data = torch.tensor(encode(txt) , dtype=torch.long)

# train and validation 
n = int(0.9*len(data)) 
train_data = data[:n]
val_data = data[n:]

block_size = 8; 
train_data[:block_size+1]

x = train_data[:block_size]
y = train_data[1:block_size+1]
for t in range(block_size):
    context = x[:t+1]
    target = y[t]


# indepent squence 
torch.manual_seed(1337)
batch_size = 4 
block_size = 8

def get_batch(split): 
    data = train_data if split == 'train' else val_data
    ix = torch.randint(len(data) - block_size , (batch_size,))
    x = torch.stack([data[i:i + block_size] for i in ix])
    y = torch.stack([data[i+1:i+block_size+1] for i in ix])
    return x, y

xb , yb = get_batch('train')

print(xb.shape, yb.shape)
print(xb)
print(yb)


# language modal
class BigramLanguageModel(nn.Module):

    def __init__(self, vocab_size):
        super().__init__()
        self.token_embedding_table = nn.Embedding(vocab_size, vocab_size)

    def forward(self, idx, targets=None):
        logits = self.token_embedding_table(idx)

#   loss 
        if targets is None: 
            loss = None
        else: 
            B , T , C = logits.shape  
            logits = logits.view(B*T , C)
            targets = targets.view(B*T)
            loss = F.cross_entropy(logits , targets)

        return logits , loss
#   genration 
    def generate(self , idx , max_new_tokens):
        for _ in range (max_new_tokens):
            logits , loss = self(idx)
            logits = logits[:,-1,:]
            probs = F.softmax(logits , dim=-1)
            idx_next = torch.multinomial(probs,num_samples=1)
            idx = torch.cat((idx,idx_next),dim=1)
        return idx    

m = BigramLanguageModel(vocab_size)
logits, loss = m(xb, yb)
print(logits.shape, loss)

# training
optimizer = torch.optim.AdamW(m.parameters(), lr=1e-3)
batch_size = 32

eval_iters = 200

@torch.no_grad()
def estimate_loss():
    out = {}
    m.eval()
    for split in ['train', 'val']:
        losses = torch.zeros(eval_iters)
        for k in range(eval_iters):
            X, Y = get_batch(split)
            logits, loss = m(X, Y)
            losses[k] = loss.item()
        out[split] = losses.mean()
    m.train()
    return out

for steps in range(10000):
    if steps % 500 == 0:
        losses = estimate_loss()
        print(f"step {steps}: train {losses['train']:.4f}, val {losses['val']:.4f}")
    xb, yb = get_batch('train')
    logits, loss = m(xb, yb)
    optimizer.zero_grad(set_to_none=True)
    loss.backward()
    optimizer.step()

print("loss after training:", loss.item())

idx = torch.zeros((1, 1), dtype=torch.long)
print(decode(m.generate(idx, max_new_tokens=100)[0].tolist()))

# xbow : har position par uske pehle ke saare positions ka average
torch.manual_seed(1337)
B, T, C = 4, 8, 2
x = torch.randn(B, T, C)

xbow = torch.zeros((B, T, C))
for b in range(B):
    for t in range(T):
        xprev = x[b, :t+1]              # (t+1, C)
        xbow[b, t] = torch.mean(xprev, 0)


# use of softmax
tril = torch.tril(torch.ones(T, T))
wei = torch.zeros((T, T))
wei = wei.masked_fill(tril == 0, float('-inf'))
wei = F.softmax(wei, dim=-1)
xbow3 = wei @ x
print(torch.allclose(xbow, xbow3))

print(x[0])
print(xbow[0])
