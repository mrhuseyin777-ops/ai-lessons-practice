import psycopg2

DB_PARAMS = {
    "host": "localhost",
    "database": "postgres",
    "user": "huseyn",
    "password": "",
    "port": "5432"
}

def setup_database():
    try:
        conn = psycopg2.connect(**DB_PARAMS)
        cur = conn.cursor()

        # pgvector extension
        cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")

        # table yarat
        cur.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                category VARCHAR(50),
                embedding vector(3)
            );
        """)

        # test üçün təmizlə
        cur.execute("TRUNCATE TABLE products;")

        # məhsullar
        data_to_insert = [
            ("Qalın Qış Gödəkçəsi", "Geyim", "[0.9, 0.1, 0.2]"),
            ("Kətan Yay Köynəyi", "Geyim", "[0.1, 0.9, 0.5]"),
            ("Klassik Kostyum", "Geyim", "[0.4, 0.3, 0.9]"),
            ("Yüngül Qaçış Ayaqqabısı", "Ayaqqabı", "[0.2, 0.9, 0.1]")
        ]

        for item in data_to_insert:
            cur.execute(
                "INSERT INTO products (name, category, embedding) VALUES (%s, %s, %s)",
                item
            )

        conn.commit()

        print("Məhsullar bazaya əlavə edildi.\n")

        # istifadəçi sorğusu
        query_vector = "[0.1, 0.8, 0.2]"

        # COSINE SIMILARITY ilə axtarış
        cur.execute(f"""
            SELECT name, embedding <=> '{query_vector}' AS distance
            FROM products
            WHERE category = 'Ayaqqabı'
            ORDER BY distance ASC
            LIMIT 1;
        """)

        result = cur.fetchone()

        print("Ən uyğun məhsul:", result[0])
        print("Cosine məsafə skoru:", result[1])

        cur.close()
        conn.close()

    except Exception as e:
        print("Xəta:", e)

if __name__ == "__main__":
    setup_database()