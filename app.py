# app.py
import streamlit as st
from plagiarism import calculate_similarity

st.set_page_config(page_title="AI Plagiarism Checker", layout="wide")
st.title("📄 AI-based Plagiarism Checker")
st.markdown("Upload two documents to compare for plagiarism.")

# File Upload Interface
col1, col2 = st.columns(2)

with col1:
    uploaded_file1 = st.file_uploader("Upload First Document", type=["txt", "pdf"])
with col2:
    uploaded_file2 = st.file_uploader("Upload Second Document", type=["txt", "pdf"])

# Reading the File Content
def read_file(file):
    if file.name.endswith('.pdf'):
        import PyPDF2
        reader = PyPDF2.PdfReader(file)
        return " ".join(page.extract_text() for page in reader.pages if page.extract_text())
    else:
        return file.read().decode("utf-8")

# Comparing the Two Files
if uploaded_file1 and uploaded_file2:
    text1 = read_file(uploaded_file1)
    text2 = read_file(uploaded_file2)

    similarity = calculate_similarity(text1, text2)
    
    # Showing Results to the User
    st.success(f"🔍 Similarity Score: **{similarity}%**")

    if similarity > 70:
        st.warning("⚠️ High similarity detected. Possible plagiarism.")
    elif similarity > 40:
        st.info("🟠 Moderate similarity. Review carefully.")
    else:
        st.success("🟢 Low similarity. Likely original.")
