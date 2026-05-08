import sqlite3

def connect_db():
    return sqlite3.connect('your_note.db')

def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    # Mudamos os nomes das colunas para inglês técnico
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            category TEXT,
            subcategory TEXT,          
            priority TEXT,
            hex_color TEXT,           
            created_at DATETIME,
            due_date DATE,
            status INTEGER          
        )
    ''')
    conn.commit()
    conn.close()

def delete_note(note_id):
    conn = connect_db()
    cursor = conn.cursor()
    # O comando DELETE remove a linha inteira baseada no ID único
    cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
    conn.commit()
    conn.close()