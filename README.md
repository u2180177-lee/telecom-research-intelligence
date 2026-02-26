
---
:::writing{variant="standard" id="readme_fixed"}
# 🛰️ Automated Telecom Research Intelligence Pipeline

**A reproducible engineering pipeline for transforming unstructured research papers into structured intelligence outputs.**

---

## 👤 Author

**Fengzhe Li**  
MSc Telecommunications, University College London  
GitHub: https://github.com/u2180177-lee  
Email: u2180177@gmail.com  

---

## 🎯 Research Motivation

This project serves as a technical prototype for an **Automated Research Intelligence Pipeline**. 

It demonstrates how engineering discipline, data robustness, and automated reporting can be combined to transform fragmented, unstructured academic sources into structured, stakeholder-ready intelligence. 

While currently demonstrated using telecommunications research, the architecture is **domain-agnostic** and designed to be easily adapted for:
* **Legal Intelligence**: Structuring case laws and regulatory filings.
* **Policy Analytics**: Monitoring and summarizing technical standards or white papers.
* **Academic Monitoring**: Automated tracking of specific research trends.

---

## 🧠 System Architecture — The Intelligence Pipeline

### 1️⃣ Ingestion Layer — Data Collection
- Automated research paper retrieval from the ArXiv API  
- Binary validation to detect HTML-masked or corrupted PDFs  
- Ensures reliable upstream data integrity  

### 2️⃣ Understanding Layer — NLP Structuring
- Local TF-IDF keyword extraction and topic categorization  
- Outputs a structured **JSON Knowledge Base**  

### 3️⃣ Intelligence Layer — Stakeholder Reporting
- Automated generation of professional **Research Digests** (>2,500 characters)  
- Converts findings into decision-oriented Markdown reports  

---

## 📊 Example Output

The pipeline automatically produces:
- `results.json` — structured research database  
- `Research_Digest.md` — stakeholder intelligence report  

---

## 📂 Project Structure

```text
src/                Core modules (fetcher, analyzer, reporter)
data/
    pdfs/           Raw research sources
    results.json    Structured knowledge base
Research_Digest.md  Generated intelligence report
requirements.txt    Dependency list

```
---

## 🚀 Quick Start

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/u2180177-lee/telecom-research-intelligence.git
cd telecom-research-intelligence
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Pipeline

**Build the knowledge base**

```bash
python src/summarize.py
```

**Generate the intelligence report**

```bash
python src/generate_report.py
```

---

## 🔬 Engineering Value

This project demonstrates:

* **Robustness:** Safe ingestion from unreliable web sources
* **Observability:** Execution metrics showing high efficiency (~0.77s/paper)
* **Impact:** Automated generation of stakeholder-focused intelligence outputs

The design principles are transferable to **legal intelligence, regulatory monitoring, and policy analytics** systems.

---

## 📬 Contact

Fengzhe Li
MSc Telecommunications, UCL
