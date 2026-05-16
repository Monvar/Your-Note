import streamlit as st

st.markdown("""
<style>

div[data-testid="stButton"] button {
    opacity: 0 !important;
    transform: scale(0.8) !important;
    transition: all 0.3s ease !important;

    background-color: #ff4b4b !important;
    color: white !important;
}

/* aparece */
div[data-testid="stButton"] button:hover {
    opacity: 1 !important;
    transform: scale(1) !important;
}

</style>
""", unsafe_allow_html=True)

st.button("Hover")