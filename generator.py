import streamlit as st

st.set_page_config(page_title="AI Learning Path Generator", page_icon="🎓", layout="wide")

# Import and add floating AI assistant (modified to left side)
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

# Header Section
st.markdown('<h1>🎓 AI-Powered Learning Path Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">✨ Transform Your Learning Journey with AI-Driven Personalization ✨</p>', unsafe_allow_html=True)
# Add this JavaScript to make the icon clickable
st.markdown("""

""", unsafe_allow_html=True)
# Stats Section
col_s1, col_s2, col_s3, col_s4 = st.columns(4)
with col_s1:
    st.markdown("""
        <div class="stats-box">
            <span class="stat-number">🚀</span>
            <div class="stat-label">Smart Planning</div>
        </div>
    """, unsafe_allow_html=True)
with col_s2:
    st.markdown("""
        <div class="stats-box">
            <span class="stat-number">🤖</span>
            <div class="stat-label">AI Assistant</div>
        </div>
    """, unsafe_allow_html=True)
with col_s3:
    st.markdown("""
        <div class="stats-box">
            <span class="stat-number">📊</span>
            <div class="stat-label">Track Progress</div>
        </div>
    """, unsafe_allow_html=True)
with col_s4:
    st.markdown("""
        <div class="stats-box">
            <span class="stat-number">🎯</span>
            <div class="stat-label">Achieve Goals</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Main Action Buttons
col1, col2, col3, col4 = st.columns(4)

with col1:
    
    st.markdown('<div class="feature-icon">📝</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-title">Create Plan</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-desc">Build your personalized learning roadmap</div>', unsafe_allow_html=True)
    if st.button("Get Started →", key="create", use_container_width=True):
        st.switch_page("pages/create_plan.py")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    
    st.markdown('<div class="feature-icon">🎯</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-title">My Learning Path</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-desc">Track your progress and achievements</div>', unsafe_allow_html=True)
    if st.button("View Path →", key="path", use_container_width=True):
        st.switch_page("pages/_My_Learning_Path.py")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    
    st.markdown('<div class="feature-icon pulse">💬</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-title">AI Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-desc">Get instant help and guidance</div>', unsafe_allow_html=True)
    if st.button("Chat Now →", key="assistant", use_container_width=True):
        st.switch_page("pages/_AI_Assistant.py")
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    
    st.markdown('<div class="feature-icon">✅ℹ</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-title">Getting Started</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-desc">Learn how to use the platform</div>', unsafe_allow_html=True)
    if st.button("Learn More →", key="info", use_container_width=True):
        st.switch_page("pages/_Getting_Started.py")
    st.markdown('</div>', unsafe_allow_html=True)
# Feature Highlights
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
    <div class="card-container">
        <h2 style="color: white; text-align: center; margin-bottom: 2rem;">🌟 Why Choose Our Platform?</h2>
    </div>
""", unsafe_allow_html=True)

feat1, feat2, feat3 = st.columns(3)

with feat1:
    st.markdown("""
        <div style="background: rgba(255,255,255,0.15); padding: 2rem; border-radius: 20px; backdrop-filter: blur(10px); height: 100%;">
            <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🧠</div>
            <h3 style="color: white; text-align: center;">AI-Powered</h3>
            <p style="color: rgba(255,255,255,0.9); text-align: center; line-height: 1.8;">
                Leverage cutting-edge AI technology powered by Gemini to create customized learning paths
            </p>
        </div>
    """, unsafe_allow_html=True)

with feat2:
    st.markdown("""
        <div style="background: rgba(255,255,255,0.15); padding: 2rem; border-radius: 20px; backdrop-filter: blur(10px); height: 100%;">
            <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">⚡</div>
            <h3 style="color: white; text-align: center;">Fast & Efficient</h3>
            <p style="color: rgba(255,255,255,0.9); text-align: center; line-height: 1.8;">
                Get your personalized learning plan in seconds with intelligent resource recommendations
            </p>
        </div>
    """, unsafe_allow_html=True)

with feat3:
    st.markdown("""
        <div style="background: rgba(255,255,255,0.15); padding: 2rem; border-radius: 20px; backdrop-filter: blur(10px); height: 100%;">
            <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">📈</div>
            <h3 style="color: white; text-align: center;">Track Progress</h3>
            <p style="color: rgba(255,255,255,0.9); text-align: center; line-height: 1.8;">
                Monitor your learning journey with detailed analytics and milestone tracking
            </p>
        </div>
    """, unsafe_allow_html=True)

# Floating Icon
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("""
    <div style="text-align: center; margin: 3rem 0;">
        <img src="https://coffscoastadventurecentre.com.au/wp-content/uploads/2019/01/fostering-leadership-skills-on-school-camp-564x387.jpg" class="floating-icon" width="300">
    </div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
    <div class="footer">
        <p style="font-size: 1.3rem; margin-bottom: 0.5rem;">Built with ❤ by <strong>Dharshini</strong></p>
        <p style="font-size: 1rem; opacity: 0.9;">Powered by <strong>Gemini AI</strong> 🤖</p>
    </div>
""", unsafe_allow_html=True)