import re
import json
import difflib
import numpy as np
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# --- Load Knowledge Base & Build Vocabulary ---
with open("knowledge_base.json", "r", encoding="utf-8") as f:
    KNOWLEDGE_BASE = json.load(f)["intents"]

corpus = []
pattern_to_intent = []
vocabulary = set()

for intent in KNOWLEDGE_BASE:
    for pattern in intent["patterns"]:
        clean_pattern = pattern.lower()
        corpus.append(clean_pattern)
        pattern_to_intent.append(intent)
        words = re.findall(r"[a-zA-Z]+", clean_pattern)
        vocabulary.update(words)

VOCAB_LIST = list(vocabulary)

# --- Initialize TF-IDF Intent Model ---
intent_vectorizer = TfidfVectorizer(ngram_range=(1, 2))
intent_matrix = intent_vectorizer.fit_transform(corpus)
CONFIDENCE_THRESHOLD = 0.30


def correct_typos(user_query):
    """Auto-corrects misspelled words against the knowledge base vocabulary."""
    tokens = re.findall(r"\w+|\W+", user_query.lower())
    corrected_tokens = []

    for token in tokens:
        if token.isalpha() and len(token) >= 4 and token not in vocabulary:
            matches = difflib.get_close_matches(token, VOCAB_LIST, n=1, cutoff=0.78)
            corrected_tokens.append(matches[0] if matches else token)
        else:
            corrected_tokens.append(token)

    return "".join(corrected_tokens)


def get_answer(user_query):
    """Matches user queries using Typo Correction + TF-IDF Cosine Similarity."""
    if not user_query or not user_query.strip():
        return {
            "text": KNOWLEDGE_BASE[0]["response"],
            "suggestions": KNOWLEDGE_BASE[0]["suggestions"]
        }

    # 1. Fix spelling typos
    cleaned_query = correct_typos(user_query.strip())

    # 2. Compute cosine similarity against trained patterns
    query_vec = intent_vectorizer.transform([cleaned_query])
    scores = cosine_similarity(query_vec, intent_matrix).flatten()
    best_idx = int(np.argmax(scores))
    best_score = scores[best_idx]

    if best_score >= CONFIDENCE_THRESHOLD:
        matched_intent = pattern_to_intent[best_idx]
        return {
            "text": matched_intent["response"],
            "suggestions": matched_intent["suggestions"]
        }

    # 3. Clean fallback with guided options
    return {
        "text": "Sorry, I don't have information on that yet. Here are some topics I can help with:",
        "suggestions": ["Departments", "Admissions", "College Hours", "Contact Info"]
    }


# --- Website Routes ---
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")


@app.route("/get")
def get_bot_response():
    user_text = request.args.get("msg", "")
    response_data = get_answer(user_query=user_text)
    return jsonify(response_data)


if __name__ == "__main__":
    app.run(debug=True)