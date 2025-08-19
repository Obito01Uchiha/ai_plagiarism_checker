AI Plagiarism Checker (Streamlit)

A simple, fast AI-based plagiarism checker that compares two documents using TF-IDF and cosine similarity. Upload .txt or .pdf files and get an instant similarity score (%) with friendly indicators.

✨ Features

📄 Upload two files (.txt or .pdf)

⚙️ TF-IDF + Cosine Similarity under the hood

📊 Clear similarity score (in %)

🟢🟠⚠️ Visual guidance (Low / Moderate / High similarity)

⚡ Runs locally via Streamlit

🗂 Project Structure
ai_plagiarism_checker/
├── app.py               # Streamlit UI
├── plagiarism.py        # Similarity logic (TF-IDF + cosine)
├── requirements.txt     # Python dependencies
└── README.md

🛠️ Tech Stack

Python 3.10+

Streamlit

scikit-learn

PyPDF2

🚀 Quick Start
1) Clone the repo
git clone https://github.com/<your-username>/ai_plagiarism_checker.git
cd ai_plagiarism_checker

2) (Recommended) Create a virtual environment

Windows (PowerShell):

python -m venv .venv
.\.venv\Scripts\Activate.ps1


macOS / Linux:

python3 -m venv .venv
source .venv/bin/activate

3) Install dependencies
pip install -r requirements.txt


Sample requirements.txt:

streamlit>=1.34.0
scikit-learn>=1.3.0
PyPDF2>=3.0.0

4) Run the app
streamlit run app.py


Open the URL shown in the terminal (e.g., http://localhost:8501).

💡 How It Works (In Short)

Read files: Text is read directly from .txt or extracted from .pdf using PyPDF2.

Vectorize: TfidfVectorizer converts both documents into numerical vectors based on term importance.

Compare: cosine_similarity computes how similar the vectors are (0 to 1), then converted to %.

🧪 Example (Code Snippet)
from plagiarism import calculate_similarity

text1 = "This is a simple example."
text2 = "This example is quite simple."
print(calculate_similarity(text1, text2))  # e.g., 86.45

✅ Interpretation Guide

≥ 70% → ⚠️ High similarity (possible plagiarism)

40–69% → 🟠 Moderate similarity (review carefully)

< 40% → 🟢 Low similarity (likely original)

These are heuristics for guidance — not legal or academic judgments.

🔐 Privacy Note

Files are processed locally and not uploaded anywhere.

No data is stored by default. If you deploy online, ensure you follow your organization’s privacy policy.

🧯 Troubleshooting

ModuleNotFoundError: No module named 'sklearn'
Install deps: pip install -r requirements.txt

PyPDF2 returns empty text
Some PDFs are scanned images. Use OCR (e.g., Tesseract) to extract text first.

Unicode/encoding errors with .txt
Ensure UTF-8 encoding. You can re-save the file as UTF-8.

Activation policy error on Windows (Activate.ps1 not allowed)
Run PowerShell as Admin:
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

🗺️ Roadmap

 Support for .docx

 Side-by-side diff / matched sentence highlights

 N-gram & paraphrase-aware similarity

 Batch comparisons & report export (PDF/CSV)

🤝 Contributing

Fork the repo

Create a feature branch: git checkout -b feat/your-feature

Commit changes: git commit -m "Add your feature"

Push: git push origin feat/your-feature

Open a Pull Request

📄 License

This project is released under the MIT License. See LICENSE .

🙌 Acknowledgements

scikit-learn team for TF-IDF & cosine utilities

Streamlit for a super simple UI framework

Appendix: Your Code (for reference)

app.py and plagiarism.py are exactly as in your message. Keep them in the project root.
