import json
import re
import string
from pathlib import Path

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

FALLBACK_ANSWER = (
    "I'm not sure about that — please contact the admissions office "
    "at admissions@college.edu or visit during office hours."
)
SIMILARITY_THRESHOLD = 0.25


def _ensure_nltk_data():
    checks = [
        ("punkt", "tokenizers/punkt"),
        ("punkt_tab", "tokenizers/punkt_tab"),
        ("stopwords", "corpora/stopwords"),
    ]
    for name, path in checks:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(name, quiet=True)


class FAQMatcher:
    def __init__(self, faq_path: str | Path):
        _ensure_nltk_data()
        self.stop_words = set(stopwords.words("english"))

        path = Path(faq_path)
        with path.open(encoding="utf-8") as f:
            self.faqs = json.load(f)

        self.questions = [item["question"] for item in self.faqs]
        self.answers = [item["answer"] for item in self.faqs]

        cleaned = [self._preprocess(q) for q in self.questions]
        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = self.vectorizer.fit_transform(cleaned)

    def _preprocess(self, text: str) -> str:
        text = text.lower()
        text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
        tokens = word_tokenize(text)
        tokens = [t for t in tokens if t.isalpha() and t not in self.stop_words]
        return " ".join(tokens)

    def get_answer(self, user_query: str) -> tuple[str, float, str]:
        if not user_query.strip():
            return "Please type a question.", 0.0, ""

        cleaned_query = self._preprocess(user_query)
        query_vector = self.vectorizer.transform([cleaned_query])
        scores = cosine_similarity(query_vector, self.faq_vectors)[0]

        best_idx = int(scores.argmax())
        best_score = float(scores[best_idx])
        matched_question = self.questions[best_idx]

        if best_score < SIMILARITY_THRESHOLD:
            return FALLBACK_ANSWER, best_score, matched_question

        return self.answers[best_idx], best_score, matched_question
