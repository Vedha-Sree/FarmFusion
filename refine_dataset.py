import pandas as pd
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_PATH = os.path.join(BASE_DIR, "data", "final_enhanced_149k_agri_dataset_embedding_ready.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "refined_agri_dataset.csv")

print("Loading dataset...")
df = pd.read_csv(INPUT_PATH)

print("Original rows:", len(df))


# ===============================
# BETTER QUALITY FILTER
# ===============================
def is_high_quality(answer):

    if not isinstance(answer, str):
        return False

    answer = answer.strip()
    words = answer.split()

    # Minimum 8 words
    if len(words) < 8:
        return False

    # Remove extremely repetitive short responses
    if len(set(words)) < 5:
        return False

    # Remove mostly numeric responses
    digit_ratio = sum(c.isdigit() for c in answer) / max(len(answer), 1)
    if digit_ratio > 0.3:
        return False

    return True


print("Filtering high-quality answers...")
df = df[df["KccAns"].apply(is_high_quality)]

print("After quality filtering:", len(df))

# ===============================
# REMOVE EXACT DUPLICATE ANSWERS
# ===============================
df = df.drop_duplicates(subset=["KccAns"])

print("After removing duplicate answers:", len(df))

df.reset_index(drop=True, inplace=True)

df.to_csv(OUTPUT_PATH, index=False)

print("Refined dataset saved to:", OUTPUT_PATH)