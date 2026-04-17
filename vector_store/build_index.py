# ===============================
# BUILD FAISS INDEX (AUTO SHAPE VERSION)
# ===============================

import os
import numpy as np
import faiss

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)

EMBED_PATH = os.path.join(ROOT_DIR, "embeddings", "agri_embeddings.npy")
INDEX_PATH = os.path.join(BASE_DIR, "agri_faiss.index")

print("Loading embeddings safely...")

# Automatically calculate size from file
file_size = os.path.getsize(EMBED_PATH)
EMBED_DIM = 384
TOTAL_ROWS = file_size // (4 * EMBED_DIM)  # float32 = 4 bytes

print("Detected rows:", TOTAL_ROWS)
print("Embedding dimension:", EMBED_DIM)

embeddings = np.memmap(
    EMBED_PATH,
    dtype="float32",
    mode="r",
    shape=(TOTAL_ROWS, EMBED_DIM)
)

index = faiss.IndexFlatIP(EMBED_DIM)

print("Adding vectors to FAISS...")
index.add(embeddings)

print("Saving index...")
faiss.write_index(index, INDEX_PATH)

print("FAISS index built successfully.")