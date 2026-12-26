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

        self.token_embedding_table = nn.Embedding(vocab_size); 

    def forward(self , idx , targets) :
        logits = self.token_embedding_table(idx)

        return logits

    m = BigramLanguageModel(vocab_size)
    out = (xb , yb)
print(out.shape);       