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
        opacity: 1 !important;
        display: block !important;
    }

    /* 2. OS BOTÕES (Invisíveis por padrão) */
    /* Miramos diretamente na classe que criamos no display.py */
    .action-buttons-container {
        opacity: 0 !important;
        transition: opacity 0.3s ease-in-out;
        margin-top: -30px; /* Puxa para cima para encostar na nota */
    }

    /* 3. O EFEITO HOVER */
    /* Quando o mouse entra na COLUNA (stColumn), mostramos os botões lá dentro */
    [data-testid="stColumn"]:hover .action-buttons-container {
        opacity: 1 !important;
    }

    /* Efeito de movimento no card ao passar o mouse */
    .note-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)