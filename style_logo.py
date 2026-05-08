import streamlit as st

def apply_logo_styles():
    st.markdown("""
<style>
    .logo-container {
        position: relative;
        font-family: 'Arial Black', sans-serif;
        height: 100px;
        display: flex;
        justify-content: center;
        align-items: center;
        margin-top: -20px;
        margin-bottom: 20px;
    }
    .horizontal-text {
        font-size: 30px; 
        letter-spacing: 0px;
        color: #31333F;
        z-index: 2;
        margin-left: 27px;
        margin-top: -30px;
    }
    .shared-o { color: #FF4B4B; width: 30px; display: inline-block; text-align: center; }
    .vertical-wrapper {
        position: absolute;
        display: flex;
        flex-direction: column;
        align-items: center;
        font-size: 30px;
        color: #31333F;
        z-index: 1;
    }
    .letter-n { margin-bottom: 0px; }
    .letter-t { margin-top: 5px; margin-bottom: 0px}
    .letter-e { margin-top: -20px; }
</style>
""", unsafe_allow_html=True)

def get_logo_html():
    return """
<div class="logo-container">
    <div class="vertical-wrapper">
        <span class="letter-n">N</span>
        <span class="letter-t">T</span>
        <span class="letter-e">E</span>
    </div>
    <div class="horizontal-text">Y<span class="shared-o">O</span>UR</div>
</div>
"""