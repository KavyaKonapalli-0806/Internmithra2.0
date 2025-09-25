import streamlit as st
from match_engine import recommend
import pandas as pd

# Load internships CSV
DATA_PATH = 'internships.csv'
raw_df = pd.read_csv(DATA_PATH, dtype=str).fillna('')
internships = raw_df.to_dict(orient='records')

st.title("PM Internship Recommender")
st.write("Find 3–5 internships for you")

# Prepare input options
education_levels = ['10th', '12th', 'Diploma', 'UG', 'PG', 'PhD']
sample_skills = sorted(list({s.strip() for s in ';'.join(raw_df['skills'].astype(str)).split(';') if s.strip()}))
sectors = sorted(list({s.strip() for s in raw_df['sector'].astype(str) if s.strip()}))

# User inputs
education = st.selectbox("Education", [""] + education_levels)
sector = st.selectbox("Sector interest", [""] + sectors)
state = st.text_input("State (location preference, leave blank for remote)")
remote_pref = st.selectbox("Prefer Remote?", ["No", "Yes"]) == "Yes"
skills_selected = st.multiselect("Your skills (tick all that apply)", sample_skills)

# Recommendation button
if st.button("Find Internships"):
    user_profile = {
        'education': education,
        'sector': sector,
        'state': state,
        'remote': remote_pref,
        'skills': skills_selected
    }

    results = recommend(user_profile, internships, top_n=5)

    st.write("### Recommended Internships:")
    if results:
        for r in results:
            st.subheader(r.get("title", "No Title"))
            st.write(f"*Score:* {r.get('score', 0)}%")
            for reason in r.get("reasons", []):
                st.write(f"- {reason}")
            st.write("---")
    else:
        st.write("No internships match your profile.")