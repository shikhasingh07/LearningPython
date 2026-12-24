import torch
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
print(data.shape , data.dtype)
print(data[:1000])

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