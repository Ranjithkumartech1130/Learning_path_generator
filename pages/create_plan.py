import streamlit as st
import google.generativeai as genai
import os
from PIL import Image
import io
from components.floating_assistant import add_floating_assistant
add_floating_assistant()
# Hide sidebar and style adjustments
st.markdown("""
    <style>
    /* Hide the sidebar */
    [data-testid="stSidebar"] {
        display: none;
    }
    
    /* Remove default Streamlit styling */
    .stApp {
        background: linear-gradient(140deg, #0b1d51 0%, #000000 50%,#2b0036 100%);
        background-attachment: fixed !important;
        background-size: 400% 400%;
        animation: massGradient 15s ease infinite;
        position: relative;
    }
    
    @keyframes massGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Animated Background Graphics */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 20% 30%, rgba(255, 255, 255, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 80% 70%, rgba(255, 255, 255, 0.08) 0%, transparent 50%),
            radial-gradient(circle at 40% 80%, rgba(255, 255, 255, 0.05) 0%, transparent 50%),
            radial-gradient(circle at 90% 20%, rgba(255, 255, 255, 0.06) 0%, transparent 50%);
        animation: floatBackground 20s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
    }
    
    @keyframes floatBackground {
        0%, 100% { transform: translate(0, 0) scale(1); }
        33% { transform: translate(30px, -30px) scale(1.1); }
        66% { transform: translate(-20px, 20px) scale(0.9); }
    }
    
    /* Geometric Shapes */
    .stApp::after {
        content: '';
        position: fixed;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background-image: 
            linear-gradient(45deg, transparent 48%, rgba(255, 255, 255, 0.03) 49%, rgba(255, 255, 255, 0.03) 51%, transparent 52%),
            linear-gradient(-45deg, transparent 48%, rgba(255, 255, 255, 0.03) 49%, rgba(255, 255, 255, 0.03) 51%, transparent 52%);
        background-size: 100px 100px;
        animation: rotateBackground 60s linear infinite;
        pointer-events: none;
        z-index: 0;
    }
    
    @keyframes rotateBackground {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Apply background to all pages */
    [data-testid="stAppViewContainer"] {
        background: transparent !important;
        position: relative;
        z-index: 1;
    }
    
    [data-testid="stHeader"] {
        background: transparent !important;
    }
    
    /* Top Navigation Bar */
    .top-nav {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(15px);
        padding: 1rem 2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        z-index: 999;
        border-bottom: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    }
    
    .nav-logo {
        color: white;
        font-size: 1.5rem;
        font-weight: 700;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .nav-items {
        display: flex;
        gap: 1rem;
        align-items: center;
    }
    
    .nav-button {
        background: rgba(255, 255, 255, 0.15);
        color: white;
        padding: 0.7rem 1.5rem;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: 600;
        text-decoration: none;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 1rem;
    }
    
    .nav-button:hover {
        background: rgba(255, 255, 255, 0.25);
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
    }
    
    /* Add padding to content to account for fixed nav */
    .block-container {
        padding-top: 6rem !important;
    }
    
    /* Move floating assistant to left */
    .floating-assistant {
        left: 20px !important;
        right: auto !important;
    }
    </style>
""", unsafe_allow_html=True)

# Top Navigation Bar
st.markdown("""
    <div class="top-nav">
        <div class="nav-logo">
            🎓 AI Learning Path
        </div>
        <div class="nav-items">
            <a href="?page=home" class="nav-button">🏠 Home</a>
            <a href="?page=create" class="nav-button">📝 Create Plan</a>
            <a href="?page=path" class="nav-button">🎯 My Path</a>
            <a href="?page=assistant" class="nav-button">💬 AI Chat</a>
            <a href="?page=started" class="nav-button">ℹ Guide</a>
        </div>
    </div>
""", unsafe_allow_html=True)

# Handle navigation
query_params = st.query_params
page = query_params.get("page", "home")

if page == "create":
    st.switch_page("pages/create_plan.py")
elif page == "path":
    st.switch_page("pages/_My_Learning_Path.py")
elif page == "assistant":
    st.switch_page("pages/_AI_Assistant.py")
elif page == "started":
    st.switch_page("pages/_Getting_Started.py")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        animation: gradientShift 10s ease infinite;
        background-size: 200% 200%;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    h1 {
        color: white !important;
        text-align: center;
        font-size: 3.5rem !important;
        font-weight: 700 !important;
        margin-bottom: 1rem !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        animation: fadeInDown 1s ease-out;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .subtitle {
        color: rgba(255, 255, 255, 0.95);
        text-align: center;
        font-size: 1.3rem;
        margin-bottom: 3rem;
        animation: fadeIn 1.5s ease-out;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    .stButton>button {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(10px);
        color: white;
        font-weight: 600;
        font-size: 1.1rem;
        border-radius: 20px;
        padding: 1.5rem 2rem;
        border: 2px solid rgba(255, 255, 255, 0.3);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        position: relative;
        overflow: hidden;
    }
    
    .stButton>button:before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: left 0.5s;
    }
    
    .stButton>button:hover:before {
        left: 100%;
    }
    
    .stButton>button:hover {
        background: rgba(255, 255, 255, 0.25);
        border-color: rgba(255, 255, 255, 0.6);
        transform: translateY(-8px) scale(1.05);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.2);
    }
    
    .floating-icon {
        animation: float 3s ease-in-out infinite;
        filter: drop-shadow(0 10px 20px rgba(0,0,0,0.2));
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        25% { transform: translateY(-20px) rotate(5deg); }
        50% { transform: translateY(-10px) rotate(-5deg); }
        75% { transform: translateY(-15px) rotate(3deg); }
    }
    
    .card-container {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 25px;
        padding: 2rem;
        margin: 2rem 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        animation: slideUp 1s ease-out;
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .feature-box {
        background: transparent !important;
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        transition: all 0.3s ease;
        border: 2px solid rgba(255, 255, 255, 0.3);
        animation: fadeIn 1s ease-out;
        animation-fill-mode: both;
        backdrop-filter: blur(10px);
    }
    
    .feature-box:nth-child(1) { animation-delay: 0.2s; }
    .feature-box:nth-child(2) { animation-delay: 0.4s; }
    .feature-box:nth-child(3) { animation-delay: 0.6s; }
    .feature-box:nth-child(4) { animation-delay: 0.8s; }
    
    .feature-box:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
        border-color: rgba(255, 255, 255, 0.6);
        background: rgba(255, 255, 255, 0.1) !important;
    }
    
    .feature-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
        display: inline-block;
        animation: bounce 2s ease-in-out infinite;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-15px); }
    }
    
    .feature-title {
        color: white;
        font-size: 1.4rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1rem;
        line-height: 1.6;
    }
    
    .pulse {
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    .footer {
        text-align: center;
        color: white;
        font-size: 1.1rem;
        padding: 2rem;
        margin-top: 4rem;
        animation: fadeIn 2s ease-out;
    }
    
    .stats-box {
        background: rgba(255, 255, 255, 0.2);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: white;
        display: block;
    }
    
    .stat-label {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1rem;
        margin-top: 0.5rem;
    }
    
    .glow {
        box-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
    }
    
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.5), transparent);
        margin: 3rem 0;
    }
    </style>
""", unsafe_allow_html=True)
# --- Page Setup ---
st.set_page_config(page_title="Create Plan", page_icon="📝", layout="wide")

st.title("📝 Create Your Personalized Learning Plan")
st.markdown("Tell us about your goals, skills, and preferences to generate a custom learning path!")


# --- Gemini API Configuration ---
try:
    api_key = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY")
    genai.configure(api_key=api_key)
except Exception as e:
    st.error(f"🚨 Gemini API key not found: {e}")
    st.stop()

# --- Model Setup ---
SYSTEM_PROMPT = (
    "You are an AI-powered Personalized Learning Path Generator. "
    "Your job is to create tailored learning paths for users based on their goals, current skills, and preferences."
)
MODEL_NAME = "gemini-2.5-flash"
model = genai.GenerativeModel(MODEL_NAME, system_instruction=SYSTEM_PROMPT)

# --- Session State Initialization ---
if 'learning_path' not in st.session_state:
    st.session_state['learning_path'] = ""
if 'goal' not in st.session_state:
    st.session_state['goal'] = ""
if 'skills' not in st.session_state:
    st.session_state['skills'] = ""
if 'preferences' not in st.session_state:
    st.session_state['preferences'] = ""

# --- Helper Function ---
def get_file_content(file):
    if file is None:
        return ""
    try:
        if file.type == "text/plain":
            return file.getvalue().decode("utf-8")
        else:
            return "[Uploaded file type not supported for preview.]"
    except Exception:
        return "[Error reading file.]"

def generate_learning_path(goal, skills, preferences, resume):
    if not goal.strip():
        return "Please enter a learning goal to get started."
    prompt = (
        f"User Goal: {goal}\nUser Skills: {skills}\nPreferences: {preferences}\nResume/Skill List: {resume}\n"
        "Generate a structured, actionable learning path with checkpoints and open resources."
    )
    try:
        response = model.generate_content(prompt)
        if hasattr(response, "text") and response.text.strip():
            return response.text
        return "Sorry, AI could not generate a path. Try refining your inputs."
    except Exception as e:
        return f"Error: {e}"

# --- User Inputs ---
col1, col2 = st.columns([2, 1])

with col1:
    goal = st.text_input("🎯 What do you want to learn?", placeholder="e.g., Become a Data Scientist", value=st.session_state['goal'])
    skills = st.text_area("🛠️ Current Skills", placeholder="List your skills", height=100, value=st.session_state['skills'])
    preferences = st.text_area("⚙️ Learning Preferences", placeholder="e.g., prefer video tutorials", height=100, value=st.session_state['preferences'])
    uploaded_file = st.file_uploader("📄 Upload Resume (optional)", type=["txt", "pdf", "docx"])

with col2:
    st.info("""
    💡 **Tips:**
    - Be specific with your goal  
    - Include experience level  
    - Mention time commitment  
    - Add preferred learning style
    """)

st.markdown("---")

# --- Buttons ---
colA, colB = st.columns([1, 1])

with colA:
    if st.button("🚀 Generate Learning Path", use_container_width=True):
        st.session_state['goal'] = goal
        st.session_state['skills'] = skills
        st.session_state['preferences'] = preferences

        with st.spinner("Creating your personalized learning path..."):
            resume_text = get_file_content(uploaded_file)
            path = generate_learning_path(goal, skills, preferences, resume_text)
            st.session_state['learning_path'] = path

        st.success("✅ Learning Path Generated! Redirecting to 'My Learning Path'...")
        st.balloons()
        st.switch_page("D:\Ai_generator\pages\_My_Learning_Path.py")

with colB:
    if st.button("🔄 Reset Form", use_container_width=True):
        st.session_state['goal'] = ""
        st.session_state['skills'] = ""
        st.session_state['preferences'] = ""
        st.session_state['learning_path'] = ""
        st.rerun()

st.markdown("---")
st.page_link("generator.py", label="🏠 Back to Home")
