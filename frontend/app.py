# import streamlit as st
# import requests

# st.set_page_config(
#     page_title="AI Resume Match Assistant",
#     page_icon="🤖",
#     layout="wide"
# )

# # Custom Styling
# st.markdown("""
# <style>
# .main {
#     background-color: #0E1117;
#     color: white;
# }

# .stButton>button {
#     width: 100%;
#     background-color: #4CAF50;
#     color: white;
#     height: 3em;
#     border-radius: 10px;
#     font-size: 16px;
# }

# .score-card {
#     padding: 20px;
#     border-radius: 15px;
#     background-color: #1E1E1E;
#     text-align: center;
#     margin: 10px;
# }

# .big-font {
#     font-size: 28px !important;
#     font-weight: bold;
# }

# .skill-box {
#     background-color: #262730;
#     padding: 10px;
#     border-radius: 10px;
#     margin: 5px;
# }
# </style>
# """, unsafe_allow_html=True)

# st.title("🤖 AI Resume Match Assistant")
# st.markdown("### AI-Powered Resume Analysis & ATS Scoring System")

# st.divider()

# # Layout
# col1, col2 = st.columns(2)

# with col1:
#     uploaded_file = st.file_uploader(
#         "Upload Resume PDF",
#         type=["pdf"]
#     )

# with col2:
#     job_description = st.text_area(
#         "Paste Job Description",
#         height=250
#     )

# analyze_button = st.button("Analyze Resume")

# if analyze_button:

#     if uploaded_file is None:
#         st.error("Please upload a resume PDF.")
    
#     elif job_description.strip() == "":
#         st.error("Please enter a job description.")

#     else:

#         with st.spinner("Analyzing Resume..."):

#             files = {
#                 "resume": uploaded_file
#             }

#             data = {
#                 "job_description": job_description
#             }

#             response = requests.post(
#                 "http://127.0.0.1:8000/analyze-resume/",
#                 files=files,
#                 data=data
#             )

#             result = response.json()

#         st.success("Analysis Completed!")

#         st.divider()

#         # Scores
#         col1, col2, col3, col4 = st.columns(4)

#         with col1:
#             st.markdown(f"""
#             <div class="score-card">
#                 <p>Final Score</p>
#                 <p class="big-font">{result['final_score']}%</p>
#             </div>
#             """, unsafe_allow_html=True)

#         with col2:
#             st.markdown(f"""
#             <div class="score-card">
#                 <p>Semantic Score</p>
#                 <p class="big-font">{result['semantic_score']}%</p>
#             </div>
#             """, unsafe_allow_html=True)

#         with col3:
#             st.markdown(f"""
#             <div class="score-card">
#                 <p>Skill Score</p>
#                 <p class="big-font">{result['skill_score']}%</p>
#             </div>
#             """, unsafe_allow_html=True)

#         with col4:
#             st.markdown(f"""
#             <div class="score-card">
#                 <p>Experience Score</p>
#                 <p class="big-font">{result['experience_score']}%</p>
#             </div>
#             """, unsafe_allow_html=True)

#         st.divider()

#         # Skills
#         col1, col2 = st.columns(2)

#         with col1:
#             st.subheader("✅ Matched Skills")

#             for skill in result["ats_analysis"]["matched_skills"]:
#                 st.markdown(
#                     f"<div class='skill-box'>{skill}</div>",
#                     unsafe_allow_html=True
#                 )

#         with col2:
#             st.subheader("❌ Missing Skills")

#             for skill in result["ats_analysis"]["missing_skills"]:
#                 st.markdown(
#                     f"<div class='skill-box'>{skill}</div>",
#                     unsafe_allow_html=True
#                 )

#         st.divider()

#         # LLM Feedback
#         st.subheader("🧠 AI Resume Suggestions")

#         st.write(result["llm_feedback"])


import os
import streamlit as st
import requests
import time

# Set page config first before any other streamlit commands/session state access
st.set_page_config(
    page_title="AI Resume Match Assistant",
    page_icon="🤖",
    layout="wide"
)

# Resolve backend API URL dynamically from secrets or environment (defaults to localhost)
try:
    if "BACKEND_API_URL" in st.secrets:
        BACKEND_API_URL = st.secrets["BACKEND_API_URL"].rstrip("/")
    else:
        BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://127.0.0.1:8000").rstrip("/")
except Exception:
    BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://127.0.0.1:8000").rstrip("/")

# Initialize session state for caching previous runs
if "cached_resume_name" not in st.session_state:
    st.session_state["cached_resume_name"] = None
if "cached_jd" not in st.session_state:
    st.session_state["cached_jd"] = ""
if "cached_result" not in st.session_state:
    st.session_state["cached_result"] = None

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Syne:wght@400;600;700;800&display=swap');

* { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #060810 !important;
    color: #e8eaf0 !important;
    font-family: 'Space Grotesk', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse at 20% 10%, #0d1f3c 0%, #060810 50%),
                radial-gradient(ellipse at 80% 90%, #12102a 0%, transparent 60%);
    background-color: #060810 !important;
}

[data-testid="stHeader"] { background: transparent !important; }

/* Noise grain overlay */
[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.03'/%3E%3C/svg%3E");
    pointer-events: none;
    z-index: 0;
    opacity: 0.4;
}

/* ─── TITLE ─── */
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2rem, 5vw, 3.4rem);
    font-weight: 800;
    background: linear-gradient(135deg, #a8edea 0%, #6c9eff 40%, #c084fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -1px;
    line-height: 1.1;
    margin-bottom: 6px;
}
.hero-sub {
    font-size: 1rem;
    color: #5a6380;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-weight: 500;
}

/* ─── UPLOAD / TEXTAREA CARDS ─── */
.input-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 24px;
    backdrop-filter: blur(12px);
    transition: border-color 0.3s;
}
.input-card:hover { border-color: rgba(108, 158, 255, 0.3); }

/* ─── BUTTON ─── */
.stButton > button {
    width: 100% !important;
    background: linear-gradient(135deg, #6c9eff, #c084fc) !important;
    color: #060810 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    letter-spacing: 0.05em !important;
    height: 3.2em !important;
    border-radius: 14px !important;
    border: none !important;
    transition: transform 0.2s, box-shadow 0.2s !important;
    box-shadow: 0 0 30px rgba(108, 158, 255, 0.25) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 0 50px rgba(108, 158, 255, 0.45) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ─── SCORE RING CARDS ─── */
.score-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin: 24px 0;
}
@media (max-width: 900px) {
    .score-grid { grid-template-columns: repeat(2, 1fr); }
}

.score-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 28px 20px;
    text-align: center;
    position: relative;
    overflow: hidden;
    animation: fadeSlideUp 0.6s ease forwards;
    opacity: 0;
    backdrop-filter: blur(10px);
}
.score-card::before {
    content: '';
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse at 50% 0%, rgba(108,158,255,0.06) 0%, transparent 70%);
    pointer-events: none;
}
.score-card:nth-child(1) { animation-delay: 0.1s; --ring-color: #6c9eff; }
.score-card:nth-child(2) { animation-delay: 0.2s; --ring-color: #a8edea; }
.score-card:nth-child(3) { animation-delay: 0.3s; --ring-color: #f9a8d4; }
.score-card:nth-child(4) { animation-delay: 0.4s; --ring-color: #fcd34d; }

@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(24px); }
    to   { opacity: 1; transform: translateY(0); }
}

.score-label {
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #5a6380;
    margin-bottom: 16px;
}

/* SVG Ring */
.ring-wrap {
    position: relative;
    width: 110px;
    height: 110px;
    margin: 0 auto 16px;
}
.ring-wrap svg {
    transform: rotate(-90deg);
    width: 110px;
    height: 110px;
}
.ring-bg { fill: none; stroke: rgba(255,255,255,0.06); stroke-width: 8; }
.ring-fg {
    fill: none;
    stroke-width: 8;
    stroke-linecap: round;
    stroke-dasharray: 283;
    stroke-dashoffset: var(--target-offset, 283);
    animation: ringDraw 1.4s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}
@keyframes ringDraw {
    from { stroke-dashoffset: 283; }
    to   { stroke-dashoffset: var(--target-offset, 283); }
}
.ring-num {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    color: #e8eaf0;
}

/* ─── SKILLS SECTION ─── */
.section-header {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.skills-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}
.skill-chip {
    padding: 7px 16px;
    border-radius: 50px;
    font-size: 0.82rem;
    font-weight: 500;
    letter-spacing: 0.03em;
    animation: popIn 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
    opacity: 0;
}
.skill-chip.matched {
    background: rgba(168, 237, 234, 0.1);
    border: 1px solid rgba(168, 237, 234, 0.3);
    color: #a8edea;
}
.skill-chip.missing {
    background: rgba(249, 168, 212, 0.08);
    border: 1px solid rgba(249, 168, 212, 0.25);
    color: #f9a8d4;
}
@keyframes popIn {
    from { opacity: 0; transform: scale(0.8); }
    to   { opacity: 1; transform: scale(1); }
}

/* ─── AI FEEDBACK CARD ─── */
.feedback-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-left: 3px solid #6c9eff;
    border-radius: 16px;
    padding: 24px 28px;
    font-size: 0.97rem;
    line-height: 1.8;
    color: #c5cae0;
    animation: fadeSlideUp 0.7s ease 0.5s forwards;
    opacity: 0;
}

/* ─── DIVIDER ─── */
.fancy-divider {
    height: 1px;
    background: linear-gradient(to right, transparent, rgba(108,158,255,0.25), transparent);
    margin: 32px 0;
}

/* ─── STREAMLIT OVERRIDES ─── */
[data-testid="stFileUploader"] {
    background: #12172e !important;
    border: 1.5px dashed rgba(108,158,255,0.55) !important;
    border-radius: 14px !important;
    padding: 8px !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: rgba(108,158,255,0.85) !important;
    background: #161d38 !important;
}
[data-testid="stFileUploader"] * {
    color: #c5cae0 !important;
}
[data-testid="stFileUploaderDropzone"] {
    background: #12172e !important;
    border-radius: 10px !important;
}
[data-testid="stTextArea"] textarea {
    background: #12172e !important;
    border: 1.5px solid rgba(108,158,255,0.35) !important;
    border-radius: 14px !important;
    color: #e8eaf0 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 0.93rem !important;
    line-height: 1.7 !important;
    caret-color: #6c9eff !important;
}
[data-testid="stTextArea"] textarea::placeholder {
    color: #3d4460 !important;
}
[data-testid="stTextArea"] textarea:focus {
    border-color: #6c9eff !important;
    background: #141a34 !important;
    box-shadow: 0 0 0 3px rgba(108,158,255,0.12) !important;
    outline: none !important;
}
[data-testid="stAlert"] {
    border-radius: 12px !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
label, .stMarkdown p {
    color: #9aa3be !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
[data-testid="stFileUploader"] button {
    background: #1e2645 !important;
    border: 1px solid rgba(108,158,255,0.4) !important;
    color: #a8b8e8 !important;
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)

# ─── HEADER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom: 32px;">
    <div class="hero-title">AI Resume Match Assistant</div>
    <div class="hero-sub">AI-Powered Resume Analysis &amp; ATS Scoring System</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

# ─── INPUTS ───────────────────────────────────────────────────────────────────
col1, col2 = st.columns(2)
with col1:
    uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])
with col2:
    job_description = st.text_area("Paste Job Description", height=250)

st.markdown("<br>", unsafe_allow_html=True)
analyze_button = st.button("⚡ Analyze Resume")

# ─── ANALYSIS ─────────────────────────────────────────────────────────────────
if analyze_button:
    if uploaded_file is None:
        st.error("Please upload a resume PDF.")
    elif job_description.strip() == "":
        st.error("Please enter a job description.")
    else:
        # Check if the inputs match the cached runs
        is_cached = (
            st.session_state["cached_resume_name"] == uploaded_file.name
            and st.session_state["cached_jd"] == job_description
            and st.session_state["cached_result"] is not None
        )

        if is_cached:
            st.info("ℹ️ Analysis already completed! Showing cached results.")
            result = st.session_state["cached_result"]
        else:
            with st.spinner("Analyzing Resume..."):
                files = {"resume": uploaded_file}
                data = {"job_description": job_description}
                try:
                    response = requests.post(
                        f"{BACKEND_API_URL}/analyze-resume/",
                        files=files,
                        data=data
                    )
                    if response.status_code == 200:
                        result = response.json()
                        # Cache the inputs and results
                        st.session_state["cached_resume_name"] = uploaded_file.name
                        st.session_state["cached_jd"] = job_description
                        st.session_state["cached_result"] = result
                        st.success("✅ Analysis Completed!")
                    else:
                        st.error(f"Backend API returned an error ({response.status_code}): {response.text}")
                        st.stop()
                except requests.exceptions.ConnectionError:
                    st.error("Could not connect to the Backend API. Please check that the backend is running.")
                    st.stop()
                except Exception as e:
                    st.error(f"An unexpected error occurred: {str(e)}")
                    st.stop()

        st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

        # ─── SCORE RING HELPER (conic-gradient, no SVG) ───────────────────────
        def ring_card(label, score, color, delay="0s"):
            pct = round(float(score), 1)
            deg = round(pct * 3.6, 1)   # 100% → 360°
            return f"""
<div style="
    background:#12172e;
    border:1px solid rgba(255,255,255,0.08);
    border-radius:16px;
    padding:22px 14px 18px;
    text-align:center;
    animation:fadeSlideUp 0.6s ease {delay} both;
">
  <p style="
    font-size:10px;
    letter-spacing:0.12em;
    text-transform:uppercase;
    color:#4a5270;
    font-weight:600;
    margin:0 0 14px;
  ">{label}</p>
  <div style="
    width:100px;height:100px;
    border-radius:50%;
    background: conic-gradient({color} 0deg {deg}deg, #1c2240 {deg}deg 360deg);
    display:flex;align-items:center;justify-content:center;
    margin:0 auto 14px;
    position:relative;
  ">
    <div style="
      width:72px;height:72px;
      border-radius:50%;
      background:#12172e;
      display:flex;align-items:center;justify-content:center;
      font-family:'Syne',sans-serif;
      font-size:1.15rem;
      font-weight:800;
      color:#e8eaf0;
    ">{pct}%</div>
  </div>
</div>"""

        c1, c2, c3, c4 = st.columns(4)
        for col, label, key, color, delay in [
            (c1, "Final Score",      "final_score",      "#6c9eff", "0.05s"),
            (c2, "Semantic Score",   "semantic_score",   "#a8edea", "0.15s"),
            (c3, "Skill Score",      "skill_score",      "#f9a8d4", "0.25s"),
            (c4, "Experience Score", "experience_score", "#fcd34d", "0.35s"),
        ]:
            with col:
                st.markdown(ring_card(label, result[key], color, delay), unsafe_allow_html=True)

        st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

        # ─── SKILLS ───────────────────────────────────────────────────────────
        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="section-header">✅ Matched Skills</div>', unsafe_allow_html=True)
            matched = result["ats_analysis"]["matched_skills"]
            chips = "".join(
                f'<span class="skill-chip matched" style="animation-delay:{i*0.07}s">{s}</span>'
                for i, s in enumerate(matched)
            )
            st.markdown(f'<div class="skills-wrap">{chips}</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="section-header">❌ Missing Skills</div>', unsafe_allow_html=True)
            missing = result["ats_analysis"]["missing_skills"]
            chips = "".join(
                f'<span class="skill-chip missing" style="animation-delay:{i*0.07}s">{s}</span>'
                for i, s in enumerate(missing)
            )
            st.markdown(f'<div class="skills-wrap">{chips}</div>', unsafe_allow_html=True)

        st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

        # ─── AI FEEDBACK ──────────────────────────────────────────────────────
        st.markdown('<div class="section-header">🧠 AI Resume Suggestions</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="feedback-card">{result["llm_feedback"]}</div>',
            unsafe_allow_html=True
        )