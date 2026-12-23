import streamlit as st
import pandas as pd
from worksheet import SAMPLES, ROLES, evidence_worksheet

st.set_page_config(page_title="AI Hiring | Evidence Worksheet",page_icon="📋",layout="wide")
st.title("AI Hiring | Evidence Worksheet")
st.caption("Recruiter workflow concept • Evidence organization • Human review")
st.warning("Fictional practice data only. No real resumes, applicant information, eligibility scores, rankings or hiring recommendations. Exact text mentions are not proof of skills.")
left,right=st.columns(2)
with left:
    profile=st.selectbox("Fictional profile",list(SAMPLES))
    st.text_area("Sample resume excerpt",SAMPLES[profile],disabled=True,height=180)
with right:
    role=st.selectbox("Illustrative role",list(ROLES))
    st.markdown("**Job requirements**")
    for item in ROLES[role]: st.write(f"• {item}")
if st.button("Prepare evidence worksheet",type="primary"):
    rows=evidence_worksheet(SAMPLES[profile],ROLES[role])
    st.subheader("Evidence for recruiter review")
    df=pd.DataFrame(rows)
    st.dataframe(df,hide_index=True,width="stretch")
    st.download_button("Download fictional evidence worksheet",df.to_csv(index=False),"demo-evidence-worksheet.csv","text/csv")
    st.subheader("Structured interview prompts")
    for row in rows: st.markdown(f"- {row['Interview prompt']}")
    st.info("Review the source and ask consistent, job-related questions. A missing mention cannot establish that someone lacks a skill.")
st.caption("Current version: deterministic phrase matching, not a validated AI model. No external processing or storage.")
