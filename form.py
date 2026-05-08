import streamlit as st
from database import connect_db
from datetime import datetime

def show_form():
    with st.form("new_note_form", clear_on_submit=True):
        st.write("### 📝 New Annotation")
        content = st.text_area("What do you need to note down?")
        
        col1, col2 = st.columns(2)
        with col1:
            category = st.selectbox("Main Category", ["Work", "Investment", "Study", "Games"])
            subcategory = st.selectbox("Also applies to:", ["None", "Work", "Investment", "Study", "Games"])
        
        with col2:
            priority = st.select_slider("Priority", ["Low", "Medium", "High", "Ultra"])
            due_date = st.date_input("Due Date")

        if st.form_submit_button("Save Note") and content:
            save_note(content, category, subcategory, priority, due_date)
            st.rerun()

def save_note(content, category, subcategory, priority, due_date):
    conn = connect_db()
    cursor = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Mapping colors to English categories
    colors = {"Work": "#3357FF", "Investment": "#33FF57", "Study": "#F333FF", "Games": "#FF3333"}
    color_val = colors.get(category, "#808080")

    cursor.execute('''
        INSERT INTO notes (content, category, subcategory, priority, hex_color, created_at, due_date, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (content, category, subcategory, priority, color_val, created_at, due_date, 0))
    conn.commit()
    conn.close()