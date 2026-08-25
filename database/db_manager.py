import mysql.connector
from mysql.connector import Error

class LibraryDB:
    def __init__(self, host="localhost", user="root", password="", database="library_db"):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
            self.cursor = self.conn.cursor(dictionary=True)
            self._create_tables()
            print("✅ Successfully connected to MySQL!")
        except Error as e:
            print(f"❌ Connection failed: {e}")
            print("\n💡 Troubleshooting:")
            print("1. Is MySQL running?")
            print("2. Check your username and password")
            print("3. Does the database 'library_db' exist?")
            raise e
    
    def _create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                author VARCHAR(255) NOT NULL,
                year INT,
                copies INT DEFAULT 1,
                available_copies INT DEFAULT 1,
                location VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()
        print("✅ Database tables ready")
    
    def add_book(self, title, author, year, copies):
        print(f"📖 Adding book: {title} by {author}")
        query = """
            INSERT INTO books (title, author, year, copies, available_copies)
            VALUES (%s, %s, %s, %s, %s)
        """
        try:
            self.cursor.execute(query, (title, author, year, copies, copies))
            self.conn.commit()
            book_id = self.cursor.lastrowid
            print(f"✅ Book added! ID: {book_id}")
            return book_id
        except Error as e:
            print(f"❌ Database error: {e}")
            return None
    
    def get_all_books(self, search=""):
        if search:
            query = "SELECT * FROM books WHERE title LIKE %s OR author LIKE %s ORDER BY title"
            search_param = f"%{search}%"
            self.cursor.execute(query, (search_param, search_param))
        else:
            self.cursor.execute("SELECT * FROM books ORDER BY title")
        return self.cursor.fetchall()
    
    def get_book_by_id(self, book_id):
        self.cursor.execute("SELECT * FROM books WHERE id = %s", (book_id,))
        return self.cursor.fetchone()
    
    def update_book(self, book_id, **kwargs):
        allowed_fields = ['title', 'author', 'year', 'copies', 'location']
        fields = []
        values = []
        for key, value in kwargs.items():
            if key in allowed_fields and value is not None:
                fields.append(f"{key} = %s")
                values.append(value)
        if not fields:
            return False
        values.append(book_id)
        query = f"UPDATE books SET {', '.join(fields)} WHERE id = %s"
        try:
            self.cursor.execute(query, values)
            self.conn.commit()
            return True
        except Error as e:
            print(f"❌ Update error: {e}")
            return False
    
    def delete_book(self, book_id):
        try:
            self.cursor.execute(
                "SELECT * FROM transactions WHERE book_id = %s AND status = 'borrowed'",
                (book_id,)
            )
            if self.cursor.fetchone():
                return False
            self.cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
            self.conn.commit()
            return True
        except Error as e:
            print(f"❌ Delete error: {e}")
            return False
    
    def close(self):
        self.conn.close()
        print("🔌 Database connection closed")