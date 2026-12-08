"""Character-level CNN for URL classification (runs on CPU)."""
import random
from collections import Counter

import numpy as np
import torch
import torch.nn as nn
from sklearn.metrics import average_precision_score

PAD, UNK = 0, 1


class CharVocab:
    """Built on TRAIN URLs only, so validation/test characters do not leak in."""

    def __init__(self, urls, min_freq=5):
        cnt = Counter(ch for u in urls for ch in u)
        chars = sorted(c for c, n in cnt.items() if n >= min_freq)
        self.stoi = {c: i + 2 for i, c in enumerate(chars)}

    def __len__(self):
        return len(self.stoi) + 2

    def encode(self, urls, max_len):
        out = np.zeros((len(urls), max_len), dtype=np.int64)
        for i, u in enumerate(urls):
            ids = [self.stoi.get(c, UNK) for c in u[:max_len]]
            out[i, :len(ids)] = ids
        return out


class CharCNN(nn.Module):
    def __init__(self, vocab_size, emb=32, filters=128, kernels=(3, 5, 7), dropout=0.3):
        super().__init__()
        self.emb = nn.Embedding(vocab_size, emb, padding_idx=PAD)
        self.convs = nn.ModuleList(nn.Conv1d(emb, filters, k, padding=k // 2) for k in kernels)
        self.drop = nn.Dropout(dropout)
        self.fc = nn.Linear(filters * len(kernels), 1)

    def forward(self, x):                       # x: (batch, max_len)
        h = self.emb(x).transpose(1, 2)         # (batch, emb, max_len)
        h = torch.cat([torch.relu(c(h)).amax(dim=2) for c in self.convs], dim=1)
        return self.fc(self.drop(h)).squeeze(1)  # logits


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


@torch.no_grad()
def predict_cnn(model, X, batch=1024):
    model.eval()
    out = [torch.sigmoid(model(torch.from_numpy(X[i:i + batch]))) for i in range(0, len(X), batch)]
    return torch.cat(out).numpy()


def train_cnn(X_tr, y_tr, X_va, y_va, vocab_size, seed=0, epochs=6, batch=256,
              lr=1e-3, weight_decay=1e-5, patience=2, verbose=True):
    """Adam + early stopping on validation PR-AUC."""
    set_seed(seed)
    model = CharCNN(vocab_size)
    opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    loss_fn = nn.BCEWithLogitsLoss()
    Xt, yt = torch.from_numpy(X_tr), torch.from_numpy(y_tr.astype(np.float32))
    best, best_state, bad = -1.0, None, 0
    g = torch.Generator().manual_seed(seed)
    for ep in range(epochs):
        model.train()
        perm = torch.randperm(len(Xt), generator=g)
        for i in range(0, len(Xt), batch):
            b = perm[i:i + batch]
            opt.zero_grad()
            loss = loss_fn(model(Xt[b]), yt[b])
            loss.backward()
            opt.step()
        ap = average_precision_score(y_va, predict_cnn(model, X_va))
        if verbose:
            print(f"    epoch {ep + 1}: loss={loss.item():.4f} val PR-AUC={ap:.4f}")
        if ap > best:
            best, bad = ap, 0
            best_state = {k: v.clone() for k, v in model.state_dict().items()}
        else:
            bad += 1
            if bad >= patience:
                break
    model.load_state_dict(best_state)
    return model
