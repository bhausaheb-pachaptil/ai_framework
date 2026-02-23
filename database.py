import sqlite3

def setup_db():
    conn = sqlite3.connect("company.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS faq (
            question TEXT,
            answer TEXT
        )
    """)

    c.execute("DELETE FROM faq")

    data = [
        ("what is price", "Our product price starts from $100."),
        ("where is my order", "Your order is being shipped."),
        ("refund policy", "Refund available within 7 days.")
    ]

    c.executemany("INSERT INTO faq VALUES (?,?)", data)
    conn.commit()
    conn.close()

def search_database(query):
    conn = sqlite3.connect("company.db")
    c = conn.cursor()

    c.execute("SELECT answer FROM faq WHERE question LIKE ?", ('%'+query+'%',))
    result = c.fetchone()

    conn.close()

    if result:
        return result[0]
    return None