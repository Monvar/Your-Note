import streamlit as st

def apply_postit_styles():
    st.markdown("""
<style>
    /* 1. O CARD (Sempre Visível) */
    .note-card {
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 5px;
        transition: transform 0.2s;
        border-left: 5px solid;
        /* Forçamos que a nota seja sempre visível */
        position: relative;
        z-index: 1;
    }


</style>
""", unsafe_allow_html=True)