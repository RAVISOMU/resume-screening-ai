import faiss
import numpy as np
import pickle

def build_index(vectors):
    dim = len(vectors[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(vectors))
    return index

def save_index(index, path):
    with open(path, "wb") as f:
        pickle.dump(index, f)

def load_index(path):
    with open(path, "rb") as f:
        return pickle.load(f)
