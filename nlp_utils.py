import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords

nltk.download("punkt")
nltk.download("stopwords")

def summarize(text, max_sentences=2):
    sentences = sent_tokenize(text)
    stop_words = set(stopwords.words("english"))

    freq = {}
    for word in word_tokenize(text.lower()):
        if word.isalpha() and word not in stop_words:
            freq[word] = freq.get(word, 0) + 1

    scores = {}
    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in freq:
                scores[sent] = scores.get(sent, 0) + freq[word]

    ranked = sorted(scores, key=scores.get, reverse=True)
    return " ".join(ranked[:max_sentences])


import spacy

nlp = spacy.load("en_core_web_sm")

def extract_skills(text, max_skills=10):
    doc = nlp(text)

    skills = []

    for chunk in doc.noun_chunks:
        phrase = chunk.text.lower().strip()

        # filter junk
        if len(phrase.split()) > 1 and len(phrase) < 40:
            if not any(word in phrase for word in ["candidate", "role", "job", "position"]):
                skills.append(phrase)

    # remove duplicates, keep order
    seen = set()
    cleaned = []
    for s in skills:
        if s not in seen:
            seen.add(s)
            cleaned.append(s)

    return cleaned[:max_skills]

