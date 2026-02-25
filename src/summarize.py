"""
UCL MSc Telecommunications - Research Pipeline v2.0
Designed for: Robust Data Processing & Engineering Observability
Author: Fengzhe Li
"""

import re
import json
import time
import argparse
from pathlib import Path
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords

# --- Engineering Metrics ---
START_TIME = time.time()

# --- Domain Knowledge (Swappable for Case Law) ---
TOPIC_DICT = {
    "Wireless & 5G/6G": ["mimo", "beamforming", "ofdm", "spectrum", "wireless"],
    "Network Security": ["encryption", "attack", "privacy", "firewall"],
    "Internet of Things": ["iot", "sensor", "mqtt", "low power"],
    "Network Routing": ["bgp", "ospf", "routing", "latency", "protocol"]
}

def analyze_paper(raw_text):
    """Domain-agnostic analysis engine."""
    # Keyword extraction logic (using TF-IDF)
    stop_words = list(stopwords.words('english')) + ['based', 'using', 'proposed']
    vectorizer = TfidfVectorizer(stop_words=stop_words, max_features=5)
    
    try:
        vectorizer.fit_transform([raw_text])
        keywords = vectorizer.get_feature_names_out().tolist()
    except:
        keywords = ["N/A"]

    # Weighted Topic Classification (Title gets 5x weight)
    scores = {topic: 0 for topic in TOPIC_DICT}
    clean_text = raw_text.lower()
    title_part = clean_text.split('\n')[0] if '\n' in clean_text else ""

    for topic, terms in TOPIC_DICT.items():
        for term in terms:
            scores[topic] += clean_text.count(term)
            if term in title_part: scores[topic] += 5 # Priority weighting
    
    assigned_topic = max(scores, key=scores.get) if max(scores.values()) > 0 else "General Telecom"

    return {
        "topic": assigned_topic,
        "keywords": keywords,
        "summary": " ".join(re.split(r'(?<=[.!?]) +', raw_text)[:2])
    }

if __name__ == "__main__":
    print("\n" + "="*50)
    print(">>> SYSTEM STATUS: INITIALIZING PIPELINE <<<")
    print("="*50)

    pdf_dir = Path("data/pdfs")
    output_file = Path("data/results.json")
    files = list(pdf_dir.glob("*.pdf"))
    
    results = []
    success_count = 0

    for path in files:
        print(f"[JOB] Analyzing: {path.name}...")
        try:
            with open(path, 'rb') as f:
                if f.read(5).startswith(b'<!DOC'): 
                    print(f"  └─ [SKIP] File is HTML-masked.")
                    continue
            
            reader = PdfReader(path)
            content = " ".join([p.extract_text() for p in reader.pages[:5]])
            
            analysis = analyze_paper(content)
            analysis["file"] = path.name
            results.append(analysis)
            success_count += 1
            print(f"  └─ [OK] Assigned Topic: {analysis['topic']}")
            
        except Exception as e:
            print(f"  └─ [FAIL] {e}")

    # Final Engineering Summary (Observability)
    duration = round(time.time() - START_TIME, 2)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\n" + "="*50)
    print(">>> PIPELINE EXECUTION SUMMARY <<<")
    print(f"Total Files Found: {len(files)}")
    print(f"Successfully Processed: {success_count}")
    print(f"Total Execution Time: {duration} seconds")
    print(f"Structured Knowledge Base: {output_file.resolve()}")
    print("="*50 + "\n")