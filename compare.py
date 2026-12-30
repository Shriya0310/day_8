
import json
import re


def load_json(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def tokenize(text):
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())


def search_chunks(question, chunks, top_k=3):
    query_words = set(tokenize(question))
    results = []

    for chunk in chunks:
        chunk_words = set(tokenize(chunk["text"]))
        score = len(query_words & chunk_words)

        if score > 0:
            results.append((score, chunk))

    results.sort(key=lambda x: x[0], reverse=True)
    return results[:top_k]


questions = load_json("questions.json")
fixed_chunks = load_json("fixed_chunks.json")
heading_chunks = load_json("heading_chunks.json")

results_summary = {}

for name, chunks in [
    ("Fixed-size", fixed_chunks),
    ("Heading-based", heading_chunks)
]:
    hits = 0

    print(f"\n===== {name} evaluation =====")

    for question in questions:
        results = search_chunks(question, chunks)

        print("\nQUESTION:", question)

        for i, (score, chunk) in enumerate(results, start=1):
            print(f"\nResult {i} | Score: {score}")
            print("Source:", chunk["metadata"]["source"])
            print("Page:", chunk["metadata"]["page"])
            print("Preview:", chunk["text"][:350].replace("\n", " "))

        answer = input(
            "\nDoes at least one result answer this question? (y/n): "
        ).strip().lower()

        if answer == "y":
            hits += 1

    hit_rate = (hits / len(questions)) * 100
    results_summary[name] = hit_rate

    print(f"\n{name} Hit Rate@3: {hit_rate:.2f}%")

print("\n===== FINAL COMPARISON =====")
for name, rate in results_summary.items():
    print(f"{name}: {rate:.2f}%")
