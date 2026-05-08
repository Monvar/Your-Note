import streamlit as st
from database import create_table
from form import show_form
from display import show_notes
from style_logo import apply_logo_styles, get_logo_html
from style_postit import apply_postit_styles

# Inicialização
create_table()

# Aplicando os dois estilos separadamente
apply_logo_styles()
apply_postit_styles()

# Exibição
st.markdown(get_logo_html(), unsafe_allow_html=True)

# Lógica do botão + na direita (mantida conforme anterior)
if 'show_note_form' not in st.session_state:
    st.session_state.show_note_form = False

col_spacer, col_btn = st.columns([0.9, 0.1])
with col_btn:
    if st.button("＋"):
        st.session_state.show_note_form = not st.session_state.show_note_form

if st.session_state.show_note_form:
    show_form()

show_notes()