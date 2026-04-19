from db import get_connection

# =========================================================
# 📄 SALES REPORT — SUPER ADMIN (ALL BRANCHES)
# =========================================================
def get_all_sales():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            s.sale_id,
            b.branch_name,
            s.product_name,
            s.gross_sales,
            s.received_amount,
            s.pending_amount,
            s.status
        FROM customer_sales s
        JOIN branches b ON s.branch_id = b.branch_id
        ORDER BY s.date DESC
    """)

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# =========================================================
# 📄 SALES REPORT — BRANCH ADMIN (ONLY OWN BRANCH)
# =========================================================
def get_branch_sales_for_admin(branch_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            sale_id,
            product_name,
            gross_sales,
            received_amount,
            pending_amount,
            status
        FROM customer_sales
        WHERE branch_id = %s
        ORDER BY date DESC
    """, (branch_id,))

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# =========================================================
# 💳 PAYMENT METHOD SUMMARY (ROLE BASED)
# =========================================================
def payment_method_summary(role, branch_id):
    conn = get_connection()
    cur = conn.cursor()

    if role == "Super Admin":
        cur.execute("""
            SELECT payment_method, COALESCE(SUM(payment_amount),0)
            FROM payment_splits
            GROUP BY payment_method
            ORDER BY 2 DESC
        """)
    else:
        cur.execute("""
            SELECT p.payment_method, COALESCE(SUM(p.payment_amount),0)
            FROM payment_splits p
            JOIN customer_sales s ON s.sale_id = p.sale_id
            WHERE s.branch_id = %s
            GROUP BY p.payment_method
            ORDER BY 2 DESC
        """, (branch_id,))

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# =========================================================
# 📈 MONTHLY SALES TREND (ROLE BASED)
# =========================================================
def monthly_sales(role, branch_id):
    conn = get_connection()
    cur = conn.cursor()

    if role == "Super Admin":
        cur.execute("""
            SELECT DATE_TRUNC('month', date) AS month,
                   SUM(gross_sales) AS total_sales
            FROM customer_sales
            GROUP BY month
            ORDER BY month
        """)
    else:
        cur.execute("""
            SELECT DATE_TRUNC('month', date) AS month,
                   SUM(gross_sales) AS total_sales
            FROM customer_sales
            WHERE branch_id = %s
            GROUP BY month
            ORDER BY month
        """, (branch_id,))

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# =========================================================
# 🏆 TOP SALES (ROLE BASED)
# =========================================================
def top_sales(role, branch_id):
    conn = get_connection()
    cur = conn.cursor()

    if role == "Super Admin":
        cur.execute("""
            SELECT product_name,
                   SUM(gross_sales) AS total_sales
            FROM customer_sales
            GROUP BY product_name
            ORDER BY total_sales DESC
            LIMIT 5
        """)
    else:
        cur.execute("""
            SELECT product_name,
                   SUM(gross_sales) AS total_sales
            FROM customer_sales
            WHERE branch_id = %s
            GROUP BY product_name
            ORDER BY total_sales DESC
            LIMIT 5
        """, (branch_id,))

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# =========================================================
# ⚠ HIGH PENDING SALES (ROLE BASED)
# =========================================================
def high_pending_sales(role, branch_id):
    conn = get_connection()
    cur = conn.cursor()

    if role == "Super Admin":
        cur.execute("""
            SELECT product_name, pending_amount
            FROM customer_sales
            WHERE pending_amount > 5000
            ORDER BY pending_amount DESC
        """)
    else:
        cur.execute("""
            SELECT product_name, pending_amount
            FROM customer_sales
            WHERE branch_id = %s
              AND pending_amount > 5000
            ORDER BY pending_amount DESC
        """, (branch_id,))

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# =========================================================
# 🏢 BRANCH CHART
# =========================================================
def get_branch_sales():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT b.branch_name, SUM(c.gross_sales)
        FROM customer_sales c
        JOIN branches b ON b.branch_id = c.branch_id
        GROUP BY b.branch_name
        ORDER BY SUM(c.gross_sales) DESC
    """)

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


def get_admin_branch_chart(branch_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT b.branch_name, SUM(c.gross_sales)
        FROM customer_sales c
        JOIN branches b ON b.branch_id = c.branch_id
        WHERE c.branch_id = %s
        GROUP BY b.branch_name
    """, (branch_id,))

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data