# ===============================
# CLEAN 149K FAISS SEARCH ENGINE
# ===============================

import sys
import os

# Add parent directory (kissan_call) to Python path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
import os
import sys
import numpy as np
import faiss
import pickle
import re
from sentence_transformers import SentenceTransformer
from services.translation_service import translate_from_english

# ===============================
# PATH FIX
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
sys.path.append(ROOT_DIR)

# ===============================
# FILE PATHS
# ===============================
INDEX_PATH = os.path.join(BASE_DIR, "agri_faiss.index")
META_PATH = os.path.join(ROOT_DIR, "embeddings", "agri_metadata.pkl")

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

TOP_K = 12
FINAL_RESULTS = 3
SIMILARITY_THRESHOLD = 0.40

CROP_BOOST = 0.20
SEASON_BOOST = 0.10
STATE_BOOST = 0.10
CATEGORY_BOOST = 0.15

# ===============================
# LOAD MODEL + INDEX
# ===============================
print("Loading embedding model...")
model = SentenceTransformer(MODEL_NAME)

print("Loading FAISS index...")
index = faiss.read_index(INDEX_PATH)

print("Loading metadata...")
with open(META_PATH, "rb") as f:
    metadata = pickle.load(f)

print("Search system ready.\n")

# ===============================
# ENTITY DETECTION
# ===============================
def detect_entities(query):
    q = query.lower()

    detected_crop = None
    detected_season = None
    detected_state = None
    detected_category = None

    for item in metadata[:2000]:  # limit scan for speed
        if not detected_crop and item.get("Crop", "").lower() in q:
            detected_crop = item.get("Crop", "").lower()
        if not detected_state and item.get("StateName", "").lower() in q:
            detected_state = item.get("StateName", "").lower()
        if not detected_category and item.get("Category", "").lower() in q:
            detected_category = item.get("Category", "").lower()

    for season in ["kharif", "rabi", "zaid"]:
        if season in q:
            detected_season = season

    return detected_crop, detected_season, detected_state, detected_category


# ===============================
# ANSWER VALIDATION
# ===============================
def is_valid_answer(answer):
    if not answer or len(answer.split()) < 4:
        return False

    if re.fullmatch(r"[0-9\s]+", answer):
        return False

    digit_ratio = sum(c.isdigit() for c in answer) / max(len(answer), 1)
    if digit_ratio > 0.4:
        return False

    return True


# ===============================
# MAIN SEARCH FUNCTION
# ===============================
def search_top_k(query, language="en"):

    detected_crop, detected_season, detected_state, detected_category = detect_entities(query)

    query_vector = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    ).astype("float32")

    distances, indices = index.search(query_vector, TOP_K)

    results = []
    seen_answers = set()

    for i, idx in enumerate(indices[0]):

        base_score = float(distances[0][i])
        data = metadata[idx]

        answer = data.get("KccAns", "")
        crop = data.get("Crop", "")
        season = data.get("Season", "")
        state = data.get("StateName", "")
        category = data.get("Category", "")
        sub_problem = data.get("Sub_problem", "")

        if base_score < SIMILARITY_THRESHOLD:
            continue

        if not is_valid_answer(answer):
            continue

        if answer in seen_answers:
            continue

        boost = 0
        explanation = []

        if detected_crop and crop.lower() == detected_crop:
            boost += CROP_BOOST
            explanation.append("Crop matched")

        if detected_season and season.lower() == detected_season:
            boost += SEASON_BOOST
            explanation.append("Season matched")

        if detected_state and state.lower() == detected_state:
            boost += STATE_BOOST
            explanation.append("State matched")

        if detected_category and category.lower() == detected_category:
            boost += CATEGORY_BOOST
            explanation.append("Category matched")

        final_score = base_score + boost
        confidence_percent = round(min(1.0, final_score) * 100, 2)

        final_answer = answer

        if language != "en":
            try:
                final_answer = translate_from_english(answer, language)
            except:
                pass

        seen_answers.add(answer)

        results.append({
            "confidence": confidence_percent,
            "semantic_score": round(base_score, 3),
            "final_score": round(final_score, 3),
            "crop": crop,
            "season": season,
            "state": state,
            "category": category,
            "sub_problem": sub_problem,
            "answer": final_answer,
            "explanation": explanation
        })

    results = sorted(results, key=lambda x: x["final_score"], reverse=True)

    if results:
        return results[:FINAL_RESULTS]

    return [{
        "confidence": 35,
        "answer": "No strong match found. Please consult local agricultural officer.",
        "explanation": ["Fallback response"]
    }]


# ===============================
# INTERACTIVE MODE
# ===============================
if __name__ == "__main__":

    while True:
        query = input("\nEnter farmer query (or type 'exit'): ")

        if query.lower() == "exit":
            break

        lang = input("Enter output language code (en/hi/ta/te/mr): ").strip()

        results = search_top_k(query, language=lang if lang else "en")

        print("\nTop Results:")
        for r in results:
            print("\n----------------------------")
            print("Confidence:", r["confidence"], "%")
            print("Crop:", r.get("crop"))
            print("Category:", r.get("category"))
            print("Answer:", r["answer"])
            print("Explanation:", ", ".join(r["explanation"]))