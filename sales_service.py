from db import get_connection

# ➜ Add New Sale
def add_sale(branch_id, name, mobile, product, gross):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO customer_sales
        (branch_id, date, name, mobile_number, product_name, gross_sales)
        VALUES (%s, CURRENT_DATE, %s, %s, %s, %s)
    """, (branch_id, name, mobile, product, gross))

    conn.commit()
    cur.close()
    conn.close()


# ➜ Add Payment (Trigger updates pending automatically)
def add_payment(sale_id, amount, method):
    conn = get_connection()
    cur = conn.cursor()

    # 1️⃣ Insert payment record
    cur.execute("""
        INSERT INTO payment_splits
        (sale_id, payment_date, payment_amount, payment_method)
        VALUES (%s, CURRENT_DATE, %s, %s)
    """, (sale_id, amount, method))

    # 2️⃣ Update ONLY received_amount (NOT pending)
    cur.execute("""
        UPDATE customer_sales
        SET received_amount = received_amount + %s
        WHERE sale_id = %s
    """, (amount, sale_id))

    # 3️⃣ Update status using auto-calculated pending_amount
    cur.execute("""
        UPDATE customer_sales
        SET status =
        CASE
            WHEN pending_amount <= 0 THEN 'Paid'
            WHEN received_amount > 0 THEN 'Partial'
            ELSE 'Pending'
        END
        WHERE sale_id = %s
    """, (sale_id,))

    conn.commit()
    cur.close()
    conn.close()

# ➜ Total Sales
def get_total_sales():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT SUM(gross_sales) FROM customer_sales")
    result = cur.fetchone()[0]

    cur.close()
    conn.close()
    return result


# ➜ Total Received
def get_total_received():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT SUM(received_amount) FROM customer_sales")
    result = cur.fetchone()[0]

    cur.close()
    conn.close()
    return result


# ➜ Total Pending
def get_total_pending():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT SUM(pending_amount) FROM customer_sales")
    result = cur.fetchone()[0]

    cur.close()
    conn.close()
    return result


# ➜ Branch Wise Sales Chart Data
def get_branch_sales():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT b.branch_name, SUM(c.gross_sales)
        FROM customer_sales c
        JOIN branches b ON b.branch_id = c.branch_id
        GROUP BY b.branch_name
        ORDER BY SUM DESC
    """)

    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

# ➜ Branch Wise Sales for ADMIN (only their branch)
def get_branch_sales_for_admin(branch_id):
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