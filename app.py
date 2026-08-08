import streamlit as st
import fitz  # PyMuPDF
import docx
import spacy
import re

# Load NLP model
nlp = spacy.load("en_core_web_sm")

# Skills list (expand as needed)
skills = ["Python", "Machine Learning", "SQL", "AWS", "Excel", "Java", "C++", "Django"]

# PDF text extraction
def extract_text_from_pdf(file):
    pdf = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text()
    return text

# DOCX text extraction
def extract_text_from_docx(file):
    doc = docx.Document(file)
    return "\n".join([p.text for p in doc.paragraphs])

# NLP entity extraction
def nlp_analysis(text):
    doc = nlp(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return entities

# Highlight skills in HTML
def highlight_text(text, skills):
    highlighted_text = text
    for skill in skills:
        pattern = re.compile(rf"\b({re.escape(skill)})\b", re.IGNORECASE)
        highlighted_text = pattern.sub(r"<mark>\1</mark>", highlighted_text)
    return highlighted_text

# Skill matching score
def highlight_skills_list(text, skills):
    found = [skill for skill in skills if skill.lower() in text.lower()]
    return found, round(len(found) / len(skills) * 100, 2)

# Streamlit UI
st.set_page_config(page_title="NLP Resume Parser", layout="wide")
st.title("📄 NLP Resume Parser with Highlighted Skills")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

if uploaded_file:
    # Extract text
    if uploaded_file.type == "application/pdf":
        resume_text = extract_text_from_pdf(uploaded_file)
    else:
        resume_text = extract_text_from_docx(uploaded_file)

    # NLP Entities
    entities = nlp_analysis(resume_text)
    found_skills, score = highlight_skills_list(resume_text, skills)

    # Show results
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📌 Extracted Entities (NLP)")
        st.write(entities)

        st.subheader("✅ Matched Skills")
        st.write(found_skills)

        st.subheader("📊 Match Score")
        st.write(f"{score}%")

    with col2:
        st.subheader("🖍 Resume with Highlighted Skills")
        highlighted_resume = highlight_text(resume_text, found_skills)
        st.markdown(highlighted_resume, unsafe_allow_html=True)
