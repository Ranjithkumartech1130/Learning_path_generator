import streamlit as st

def add_floating_assistant():
    """
    Adds a floating, animated AI assistant icon to the Streamlit app.
    Clicking the icon triggers navigation to the 'AI Assistant' page.
    This function should be called right after st.set_page_config() on EVERY page.
    """
    
    # --- 1. Custom CSS for Floating Icon and Hiding the Streamlit Button ---
    st.markdown("""
        <style>
        /* Global font for better aesthetics */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        body { font-family: 'Inter', sans-serif; }

        /* Define theme variables for easy color changes */
        :root {
            --primary-start: #667eea; /* Purple-Blue */
            --primary-end: #764ba2;   /* Deep Purple */
            --secondary-start: #ff4757; /* Bright Red */
            --secondary-end: #ff6348;   /* Orange-Red */
        }
        
        /* Floating AI Assistant Container */
        .floating-assistant {
            position: fixed;
            bottom: 30px;
            right: 30px; /* <--- CRITICAL CHANGE: Icon is now on the right side */
            z-index: 9999;
            /* Main floating animation */
            animation: floatAssistant 3s ease-in-out infinite;
        }
        
        @keyframes floatAssistant {
            0%, 100% { 
                transform: translateY(0px) rotate(0deg);
            }
            25% { 
                transform: translateY(-20px) rotate(-8deg);
            }
            50% { 
                transform: translateY(-10px) rotate(8deg);
            }
            75% { 
                transform: translateY(-15px) rotate(-5deg);
            }
        }
        
        /* The main clickable button/icon */
        .assistant-button {
            width: 85px;
            height: 85px;
            border-radius: 50%;
            /* Use defined CSS variables for gradient background */
            background: linear-gradient(135deg, var(--primary-start) 0%, var(--primary-end) 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            box-shadow: 0 10px 35px rgba(102, 126, 234, 0.6);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            border: 4px solid white;
            position: relative;
            overflow: hidden;
        }
        
        .assistant-button:hover {
            transform: scale(1.25) rotate(15deg);
            box-shadow: 0 20px 50px rgba(102, 126, 234, 0.9);
        }
        
        /* Inner pulse effect */
        .assistant-button::before {
            content: '';
            position: absolute;
            width: 100%;
            height: 100%;
            background: radial-gradient(circle, rgba(255,255,255,0.4) 0%, transparent 70%);
            animation: pulse 2s ease-in-out infinite;
        }
        
        @keyframes pulse {
            0%, 100% { 
                transform: scale(0.7); 
                opacity: 0.6; 
            }
            50% { 
                transform: scale(1.3); 
                opacity: 0; 
            }
        }
        
        /* Icon styling */
        .assistant-icon {
            font-size: 3rem;
            position: relative;
            z-index: 1;
            color: white; /* Ensure the emoji/icon is white */
            animation: iconRotate 4s linear infinite;
        }
        
        @keyframes iconRotate {
            0% { transform: rotate(0deg) scale(1); }
            25% { transform: rotate(10deg) scale(1.1); }
            50% { transform: rotate(0deg) scale(1); }
            75% { transform: rotate(-10deg) scale(1.1); }
            100% { transform: rotate(0deg) scale(1); }
        }
        
        /* Tooltip on hover */
        .assistant-tooltip {
            position: absolute;
            bottom: 95px;
            left: 50%; /* Stays centered relative to the icon */
            transform: translateX(-50%);
            background: white;
            color: #333;
            padding: 0.7rem 1.2rem;
            border-radius: 12px;
            font-size: 1rem;
            font-weight: 600;
            white-space: nowrap;
            opacity: 0;
            pointer-events: none;
            transition: all 0.3s ease;
            box-shadow: 0 8px 20px rgba(0,0,0,0.25);
        }
        
        .assistant-tooltip::after {
            content: '';
            position: absolute;
            top: 100%;
            left: 50%;
            transform: translateX(-50%);
            border: 8px solid transparent;
            border-top-color: white;
        }
        
        .floating-assistant:hover .assistant-tooltip {
            opacity: 1;
            bottom: 100px;
        }
        
        /* Outer ripple effect */
        .ripple {
            position: absolute;
            width: 100%;
            height: 100%;
            border-radius: 50%;
            border: 3px solid rgba(255, 255, 255, 0.6);
            animation: ripple 2s ease-out infinite;
            pointer-events: none;
        }
        
        .ripple:nth-child(2) { animation-delay: 0.5s; }
        .ripple:nth-child(3) { animation-delay: 1s; }
        
        @keyframes ripple {
            0% { transform: scale(1); opacity: 0.8; }
            100% { transform: scale(2.5); opacity: 0; }
        }
        
        /* Outer glow */
        .assistant-glow {
            position: absolute;
            width: 120%;
            height: 120%;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(102, 126, 234, 0.5) 0%, transparent 70%);
            filter: blur(20px);
            animation: glow 2s ease-in-out infinite alternate;
            pointer-events: none;
        }
        
        @keyframes glow {
            from { transform: scale(1); opacity: 0.5; }
            to { transform: scale(1.3); opacity: 0.8; }
        }
        
        /* Click me indicator */
        .click-indicator {
            position: absolute;
            top: -10px;
            right: -10px;
            /* Use defined CSS variables */
            background: linear-gradient(135deg, var(--secondary-start) 0%, var(--secondary-end) 100%);
            color: white;
            border-radius: 50%;
            width: 32px;
            height: 32px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.9rem;
            font-weight: 700;
            animation: indicatorBounce 1s ease-in-out infinite;
            box-shadow: 0 0 15px rgba(255, 71, 87, 0.6);
            border: 2px solid white;
            z-index: 2;
        }
        
        @keyframes indicatorBounce {
            0%, 100% { transform: scale(1) translateY(0); }
            50% { transform: scale(1.2) translateY(-5px); }
        }
        
        /* CRITICAL: Hides the actual Streamlit button (The trigger) */
        .assistant-btn-container {
            position: fixed !important;
            bottom: -200px !important;
            left: -200px !important;
            visibility: hidden !important;
            opacity: 0 !important;
            pointer-events: none !important;
            height: 0 !important;
            width: 0 !important;
        }

        /* Shine effect on hover */
        .assistant-button::after {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: linear-gradient(45deg, transparent, rgba(255,255,255,0.3), transparent);
            transform: rotate(45deg);
            transition: all 0.5s;
        }
        
        .assistant-button:hover::after {
            left: 100%;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # --- 2. Floating AI Assistant HTML (The Visible Icon) ---
    # The 'onclick' event here triggers the hidden Streamlit button
    st.markdown("""
        
    """, unsafe_allow_html=True)
    
    # --- 3. The Hidden Streamlit Button (The Navigation Trigger) ---
    # This entire container is hidden by the CSS class above.
    # We must keep the st.button() to trigger the server-side navigation.
    st.markdown('''<div class="floating-assistant">
            <div class="assistant-tooltip">💬 Open AI Assistant</div>
            <div class="assistant-glow"></div>
            <div class="ripple"></div>
            <div class="ripple"></div>
            <div class="ripple"></div>
            <div class="click-indicator">✨</div>
            <div class="assistant-button" onclick="document.getElementById('assistantNavBtn').click()">
                <div class="assistant-icon">🤖</div>
            </div>
        </div>''', unsafe_allow_html=True)
    
    # The actual, functional (but hidden) Streamlit button
    if st.button("Trigger AI Assistant ", key="assistantNavBtn"):
        try:
            # Try to navigate to the common page name (with underscore)
            st.switch_page("pages/_AI_Assistant.py")
        except Exception:
            # Fallback: try the page name without an underscore
            try:
                st.switch_page("pages/AI_Assistant.py")
            except Exception as e:
                # Last resort error message if neither page exists
                st.error(f"⚠️ Could not navigate to AI Assistant page. Please ensure a page exists at 'pages/_AI_Assistant.py' or 'pages/AI_Assistant.py'")
    
    st.markdown('</div>', unsafe_allow_html=True)

# --- EXAMPLE USAGE (For Testing) ---
# This section demonstrates how to use the function in a Streamlit app.
if __name__ == '__main__':
    st.set_page_config(
        page_title="Homepage Example",
        page_icon="🏠",
        layout="centered"
    )

    # Call the floating assistant function immediately after set_page_config
    add_floating_assistant()
    
    st.title("Welcome to the Example App 🚀")
    st.markdown(
        """
        This is a demo page. Notice the **floating AI assistant icon (🤖)**
        is now in the **bottom right corner**.
        
        Click it to test the seamless navigation!
        
        ### How the Navigation Works:
        The interactive floating icon is pure HTML/CSS/JS. When you click it, 
        a JavaScript command finds and "clicks" a special Streamlit button that is 
        completely hidden off-screen. This hidden button is the only element that 
        can trigger the server-side `st.switch_page` function.
        
        **To see the navigation succeed**, you must have a Streamlit page file 
        (e.g., `_AI_Assistant.py`) inside your project's `pages/` folder.
        """
    )
    
    st.divider()
    
    for i in range(20):
        st.write(f"Scrollable Content Line {i+1}")
