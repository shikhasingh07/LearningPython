import torch
# reading my data set 
with open('input.txt' , 'r' , encoding='utf-8') as f:
    txt = f.read()

print("length of dataset in char: " , len(txt)); 
print(txt[:1000])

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