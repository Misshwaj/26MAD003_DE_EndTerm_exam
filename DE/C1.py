import sqlite3
import pandas as pd

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# ---------- creating tables ----------
cur.execute("""
CREATE TABLE books (
    book_id INTEGER PRIMARY KEY,
    title   TEXT,
    genre   TEXT,
    price   INTEGER
)""")

cur.execute("""
CREATE TABLE sales (
    sale_id   INTEGER PRIMARY KEY,
    book_id   INTEGER,
    qty       INTEGER,
    sale_date TEXT,
    city      TEXT,
    payment   TEXT,
    FOREIGN KEY (book_id) REFERENCES books(book_id)
)""")

books = [
    (1, 'python', 'tech', 450),
    (2, 'data', 'tech', 600),
    (3, 'gita', 'sprit', 300),
    (4, 'lane', 'fiction', 350),
    (5, 'space', 'science', 500),
    (6, 'cook', 'life', 250),
]

sales = [
    (201, 1, 3, '2026-11-02', 'jaipur', 'UPI'),
    (202, 2, 1, '2026-11-02', 'delhi', 'CARD'),
    (203, 1, 1, '2026-11-05', 'jaipur', None),     # payment missing
    (204, 4, 3, '2026-11-07', 'mumbai', 'UPI'),
    (205, 3, 2, '2026-11-08', 'jaipur', 'CASH'),
    (206, 5, 1, '2026-11-10', 'delhi', 'UPI'),
    (207, 2, 2, '2026-11-12', 'mumbai', 'CARD'),
    (208, 4, 1, '2026-11-15', 'delhi', None),      # payment missing
    (209, 1, 1, '2026-11-18', 'mumbai', 'UPI'),
    (210, 5, 2, '2026-11-20', 'jaipur', 'CARD'),
]

cur.executemany("INSERT INTO books VALUES (?,?,?,?)", books)
cur.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?)", sales)
conn.commit()


# ---------- a) books with revenue more than average ----------
# book_sales -> units and revenue of each SOLD book (inner join so 'cook' with 0 sales is not counted)
# stats      -> average revenue and total revenue of the sold books
query_a = """
WITH book_sales AS (
    SELECT b.book_id,
           b.title,
           b.genre,
           SUM(s.qty)           AS units,
           SUM(s.qty * b.price) AS revenue
    FROM books b
    JOIN sales s ON b.book_id = s.book_id
    GROUP BY b.book_id, b.title, b.genre
),
stats AS (
    SELECT AVG(revenue) AS avg_revenue,
           SUM(revenue) AS total_revenue
    FROM book_sales
)
SELECT bs.title,
       bs.genre,
       bs.units,
       bs.revenue,
       ROUND(bs.revenue * 100.0 / st.total_revenue, 2) AS share_pct
FROM book_sales bs
CROSS JOIN stats st
WHERE bs.revenue > st.avg_revenue
ORDER BY bs.revenue DESC;
"""

print("a) Books with revenue above average:")
print(pd.read_sql_query(query_a, conn).to_string(index=False))


# ---------- b) the average (and total) i compared with ----------
query_b = """
WITH book_sales AS (
    SELECT b.book_id,
           SUM(s.qty)           AS units,
           SUM(s.qty * b.price) AS revenue
    FROM books b
    JOIN sales s ON b.book_id = s.book_id
    GROUP BY b.book_id
)
SELECT ROUND(AVG(revenue), 2) AS avg_revenue,
       SUM(revenue)           AS total_revenue
FROM book_sales;
"""
print("\nb) Average revenue used for comparison:")
print(pd.read_sql_query(query_b, conn).to_string(index=False))

# just to check all the books revenue (helps to verify the answer)
check = """
SELECT b.title, SUM(s.qty) AS units, SUM(s.qty * b.price) AS revenue
FROM books b JOIN sales s ON b.book_id = s.book_id
GROUP BY b.book_id ORDER BY revenue DESC;
"""
print("\n(all sold books revenue - for checking)")
print(pd.read_sql_query(check, conn).to_string(index=False))


# ---------- c) count of sales with missing payment WITHOUT using WHERE ----------
# COUNT(*) counts every row, COUNT(payment) skips NULLs
# so the difference = number of NULL payments
query_c = """
SELECT COUNT(*) - COUNT(payment) AS missing_payment
FROM sales;
"""
print("\nc) Sales with missing payment:")
print(pd.read_sql_query(query_c, conn).to_string(index=False))

conn.close()
