import tempfile
import json
import streamlit as st
from pdf_reader import read_pdf
from llm import ask_llm

st.set_page_config(page_title="AI Resume Analyzer",page_icon="🤖",layout="wide")

st.markdown("""
<style>
.block-container{padding-top:2rem;}
</style>
""",unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;color:#4CAF50;'>🤖 AI Resume Analyzer</h1><h4 style='text-align:center;color:gray;'>AI Powered ATS Resume Checker</h4>",unsafe_allow_html=True)
st.divider()

c1,c2=st.columns(2)
with c1:
    uploaded_file=st.file_uploader("📄 Upload Resume",type=["pdf"])
with c2:
    job_description=st.text_area("📝 Job Description",height=250)

_,mid,_=st.columns([1,2,1])
with mid:
    analyze=st.button("🚀 Analyze Resume",use_container_width=True)

if analyze:
    if uploaded_file is None:
        st.error("Please upload a resume.")
        st.stop()
    if not job_description.strip():
        st.error("Please enter Job Description.")
        st.stop()

    with st.spinner("Analyzing Resume..."):
        with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as f:
            f.write(uploaded_file.read())
            temp_path=f.name

        resume_text=read_pdf(temp_path)
        resume=ask_llm(resume_text,job_description)

    st.success("Analysis Completed Successfully ✅")
    st.subheader("📊 ATS Score")
    st.progress(resume.match_percentage/100)
    st.markdown(f"## {resume.match_percentage}%")

    x,y=st.columns(2)
    x.info(f"👤 Name\n\n{resume.name}")
    y.info(f"📧 Email\n\n{resume.email}")

    l,r=st.columns(2)
    with l:
        st.subheader("✅ Skills")
        for s in resume.skills:
            st.success(s)
    with r:
        st.subheader("❌ Missing Skills")
        for s in resume.missing_skills:
            st.error(s)

    st.subheader("📂 Projects")
    for p in resume.projects:
        st.write("📌",p)

    st.subheader("💼 Experience")
    st.write(resume.experience)

    st.subheader("⭐ Recommendation")
    st.info(resume.recommendation)

    report={
        "name":resume.name,
        "email":resume.email,
        "skills":resume.skills,
        "projects":resume.projects,
        "experience":resume.experience,
        "match_percentage":resume.match_percentage,
        "missing_skills":resume.missing_skills,
        "recommendation":resume.recommendation
    }

    st.download_button("📥 Download Report",json.dumps(report,indent=4),"resume_report.json","application/json")
