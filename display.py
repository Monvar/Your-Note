import streamlit as st
from database import connect_db, delete_note

def show_notes():
    st.write("---")
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM notes ORDER BY status ASC, created_at DESC')
    notes = cursor.fetchall()

    if not notes:
        st.info("No notes found. Click the '+' button to add one!")
        return

    cols = st.columns(3)
    for i, note in enumerate(notes):
        n_id, txt, cat, sub, prio, color, _, _, status = note
        
        with cols[i % 3]:
            final_color = "#D3D3D3" if status == 1 else color
            
            # Parte 1: O Card da Nota
            st.markdown(f"""
                <div class="note-card" style="background-color: {final_color}22; border-left: 5px solid {final_color};">
                    <small>{cat} {f'+ {sub}' if sub != 'None' else ''}</small><br>
                    <strong>{txt}</strong>
                </div>
            """, unsafe_allow_html=True)
            
            # Parte 2: O Container dos Botões
            # Usamos uma div vazia apenas para servir de âncora para o CSS
            st.markdown('<div class="action-buttons-container">', unsafe_allow_html=True)
            
            btn_col1, btn_col2 = st.columns(2)
            with btn_col1:
                if status == 0:
                    if st.button("Complete", key=f"done_{n_id}"):
                        cursor.execute('UPDATE notes SET status = 1 WHERE id = ?', (n_id,))
                        conn.commit()
                        st.rerun()
                else:
                    st.write("✅ Done")
            
            with btn_col2:
                if st.button("🗑️ Delete", key=f"del_{n_id}"):
                    delete_note(n_id)
                    st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True) # Fecha a action-buttons-container
            
    conn.close()