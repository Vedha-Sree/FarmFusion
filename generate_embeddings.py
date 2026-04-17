# ===============================
# SAFE MULTILINGUAL EMBEDDING GENERATION (149K VERSION)
# ===============================

import os
import pandas as pd
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

# ===============================
# CONFIGURATION
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(BASE_DIR, "data", "refined_agri_dataset.csv")

EMBED_PATH = os.path.join(BASE_DIR, "embeddings", "agri_embeddings.npy")
META_PATH = os.path.join(BASE_DIR, "embeddings", "agri_metadata.pkl")

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
BATCH_SIZE = 32   # Safe for 8GB RAM


# ===============================
# LOAD DATA
# ===============================
def load_data(path):
    print("Loading dataset...")
    df = pd.read_csv(path)

    # Ensure correct column exists
    if "combined_text" not in df.columns:
        raise ValueError("Column 'combined_text' not found in dataset.")

    df = df.dropna(subset=["combined_text"])
    df = df.astype(str)

    print("Rows after cleaning:", len(df))

    return df


# ===============================
# MAIN FUNCTION
# ===============================
def main():

    df = load_data(DATA_PATH)
    texts = df["combined_text"].tolist()

    print("Loading multilingual embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    os.makedirs(os.path.join(BASE_DIR, "embeddings"), exist_ok=True)

    # Prepare memory-mapped array (safe for RAM)
    embedding_dim = 384
    memmap = np.memmap(
        EMBED_PATH,
        dtype="float32",
        mode="w+",
        shape=(len(texts), embedding_dim)
    )

    print("Generating embeddings safely...")

    index = 0

    for i in tqdm(range(0, len(texts), BATCH_SIZE)):
        batch = texts[i:i + BATCH_SIZE]

        batch_embeddings = model.encode(
            batch,
            convert_to_numpy=True,
            show_progress_bar=False,
            normalize_embeddings=True
        ).astype("float32")

        memmap[index:index + len(batch_embeddings)] = batch_embeddings
        index += len(batch_embeddings)

    memmap.flush()
    print("Embeddings saved to:", EMBED_PATH)

    # Save metadata separately
    print("Saving metadata...")
    metadata = df.to_dict(orient="records")

    with open(META_PATH, "wb") as f:
        pickle.dump(metadata, f)

    print("Metadata saved to:", META_PATH)
    print("Embedding generation completed successfully.")


if __name__ == "__main__":
    main()