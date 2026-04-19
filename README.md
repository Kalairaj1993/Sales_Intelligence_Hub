# 📊 Sales Intelligence Hub

### Sales Analytics & Financial Tracking System (Python + MySQL + Streamlit)

## 📌 Project Overview

**Sales Intelligence Hub** is a complete data analytics system designed to track sales, payments, pending amounts and branch performance.

The project simulates a **real-world company dashboard** where:

* Super Admin can view **overall company analytics**
* Branch Admin can view **branch-wise analytics only**
* SQL analytics queries provide business insights
* Automated triggers maintain financial consistency

This project demonstrates **Database + SQL + Python + Data Analytics + Dashboard skills**.

---

## 🧰 Tech Stack

| Layer         | Technology             |
| ------------- | ---------------------- |
| Database      | MySQL                  |
| Backend       | Python                 |
| Data Analysis | Pandas                 |
| Visualization | Plotly                 |
| Dashboard     | Streamlit              |
| Connector     | mysql-connector-python |

---

## 🗄️ Database Schema

### 1️⃣ Branch Table

Stores company branches.

| Column      | Type     |
| ----------- | -------- |
| branch_id   | INT (PK) |
| branch_name | VARCHAR  |
| city        | VARCHAR  |

---

### 2️⃣ Users Table

Stores login roles.

| Column    | Type                                 |
| --------- | ------------------------------------ |
| user_id   | INT (PK)                             |
| username  | VARCHAR                              |
| password  | VARCHAR                              |
| role      | VARCHAR (super_admin / branch_admin) |
| branch_id | INT (FK)                             |

---

### 3️⃣ Products Table

Stores product catalog.

| Column       | Type     |
| ------------ | -------- |
| product_id   | INT (PK) |
| product_name | VARCHAR  |
| price        | DECIMAL  |

---

### 4️⃣ Sales Table

Stores all sales transactions.

| Column       | Type     |
| ------------ | -------- |
| sale_id      | INT (PK) |
| product_id   | INT      |
| branch_id    | INT      |
| quantity     | INT      |
| total_amount | DECIMAL  |
| sale_date    | DATE     |

---

### 5️⃣ Payments Table

Stores payment details.

| Column         | Type     |
| -------------- | -------- |
| payment_id     | INT (PK) |
| sale_id        | INT      |
| amount_paid    | DECIMAL  |
| payment_method | VARCHAR  |
| payment_date   | DATE     |

---

## ⚙️ MySQL Trigger

### Auto Update Pending Amount

Whenever payment is inserted, pending gets reduced automatically.

```sql
CREATE TRIGGER update_pending
AFTER INSERT ON payments
FOR EACH ROW
UPDATE sales
SET pending_amount = pending_amount - NEW.amount_paid
WHERE sale_id = NEW.sale_id;
```

---

## 📥 Sample Data

Includes realistic data for:

* 3 Branches
* 5 Products
* 200+ Sales records
* Multiple payment methods

---

## 🧠 15 SQL Analytical Queries

### 1 Total Sales

```sql
SELECT SUM(gross_sales) FROM customer_sales;
```

### 2 Total Received

```sql
SELECT SUM(received_amount) FROM customer_sales;
```

### 3 Total Pending

```sql
SELECT SUM(pending_amount) FROM customer_sales;
```

### 4 Branch Wise Sales

```sql
SELECT branch_id, SUM(gross_sales)
FROM customer_sales
GROUP BY branch_id;
```

### 5 Monthly Sales

```sql
SELECT DATE_TRUNC('month', date), SUM(gross_sales)
FROM customer_sales
GROUP BY 1;
```

### 6 Top Selling Products

```sql
SELECT product_name, SUM(gross_sales)
FROM customer_sales
GROUP BY product_name
ORDER BY 2 DESC LIMIT 5;
```

### 7 High Pending Customers

```sql
SELECT name, pending_amount
FROM customer_sales
WHERE pending_amount > 5000;
```

### 8 Payment Method Usage

```sql
SELECT payment_method, SUM(payment_amount)
FROM payment_splits
GROUP BY payment_method;
```

### 9 Closed Sales Count

```sql
SELECT COUNT(*) FROM customer_sales WHERE status='Close';
```

### 10 Open Sales Count

```sql
SELECT COUNT(*) FROM customer_sales WHERE status='Open';
```

### 11 Average Sale Value

```sql
SELECT AVG(gross_sales) FROM customer_sales;
```

### 12 Highest Single Sale

```sql
SELECT MAX(gross_sales) FROM customer_sales;
```

### 13 Branch Pending Summary

```sql
SELECT branch_id, SUM(pending_amount)
FROM customer_sales
GROUP BY branch_id;
```

### 14 Sales Count per Branch

```sql
SELECT branch_id, COUNT(*)
FROM customer_sales
GROUP BY branch_id;
```

### 15 Payments Per Month

```sql
SELECT DATE_TRUNC('month', payment_date), SUM(payment_amount)
FROM payment_splits
GROUP BY 1;
```
---

## 🔌 Python–MySQL Connection

```python
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="sales_db"
)

cursor = conn.cursor()
```

---

## 📊 Streamlit Dashboard Features

### 🔐 Login Roles

| Role         | Access            |
| ------------ | ----------------- |
| Super Admin  | All branches      |
| Branch Admin | Only their branch |

### 📈 Dashboard Modules

* KPI Cards (Revenue, Received, Pending)
* Payment Method Charts
* Monthly Sales Trend
* Branch Comparison
* SQL Analytics Section

---

## 🖥️ Run the Project

### 1️⃣ Install Requirements

```bash
pip install streamlit pandas plotly mysql-connector-python
```

### 2️⃣ Run App

```bash
streamlit run app.py
```

---

## 📷 Dashboard Preview

<img width="1885" height="857" alt="image" src="https://github.com/user-attachments/assets/13377584-efde-43c3-9c31-3335cbad46bb" />

---

## 🎯 Learning Outcomes

This project proves skills in:

✔ Database Design
✔ SQL Joins & Analytics
✔ Triggers
✔ Python Database Integration
✔ Data Visualization
✔ Role Based Dashboard
✔ Real Business Problem Solving

---

## Project Folder Structure 📁
```bash
Sales-Intelligence-Hub/
│
├── app.py
├── dashboard.py
├── db.py
├── sales_service.py
├── queries.py
│
├── database_schema.sql
├── triggers.sql
├── sample_data.sql
├── analytical_queries.sql
│
├── README.md
└── docs/
    └── Project_Documentation.ppt
```
---

## 👨‍💻 Author

**Kalairaj K**
Data Science Learner | Python | SQL | Analytics

---
