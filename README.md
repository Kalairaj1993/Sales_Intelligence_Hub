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
## ✨ Features

• Secure Login System (Role Based Access)  
• Branch-wise Data Filtering  
• Automated Pending Amount Trigger  
• Real-time SQL Analytics  
• Interactive Charts using Plotly  
• Clean Streamlit Dashboard UI  
• End-to-End Data Pipeline (MySQL → Python → Dashboard)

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

| Column         | Type     |
|----------------|----------|
| sale_id        | INT (PK) |
| product_id     | INT |
| branch_id      | INT |
| quantity       | INT |
| total_amount   | DECIMAL |
| pending_amount | DECIMAL |
| sale_date      | DATE |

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

### 1. Total Revenue

```sql
SELECT SUM(total_amount) AS total_revenue FROM sales;
```

### 2. Total Amount Received

```sql
SELECT SUM(amount_paid) AS total_received FROM payments;
```

### 3. Total Pending Amount

```sql
SELECT SUM(pending_amount) AS total_pending FROM sales;
```

### 4. Branch Wise Revenue

```sql
SELECT branch_id, SUM(total_amount) revenue
FROM sales
GROUP BY branch_id;
```

### 5. Monthly Sales Trend

```sql
SELECT DATE_FORMAT(sale_date,'%Y-%m') month,
SUM(total_amount)
FROM sales
GROUP BY month;
```

### 6. Top Selling Products

```sql
SELECT p.product_name, SUM(s.total_amount) revenue
FROM sales s
JOIN products p ON s.product_id=p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC LIMIT 5;
```

### 7. Highest Pending Sales

```sql
SELECT sale_id, pending_amount
FROM sales
ORDER BY pending_amount DESC LIMIT 5;
```

### 8. Payment Method Summary

```sql
SELECT payment_method, SUM(amount_paid)
FROM payments
GROUP BY payment_method;
```

### 9. Fully Paid Sales Count

```sql
SELECT COUNT(*) FROM sales WHERE pending_amount=0;
```

### 10. Pending Sales Count

```sql
SELECT COUNT(*) FROM sales WHERE pending_amount>0;
```

### 11. Average Sale Value

```sql
SELECT AVG(total_amount) FROM sales;
```

### 12. Highest Single Sale

```sql
SELECT MAX(total_amount) FROM sales;
```

### 13. Branch Pending Summary

```sql
SELECT branch_id, SUM(pending_amount)
FROM sales
GROUP BY branch_id;
```

### 14. Sales Count per Branch

```sql
SELECT branch_id, COUNT(*)
FROM sales
GROUP BY branch_id;
```

### 15. Payments Per Month

```sql
SELECT DATE_FORMAT(payment_date,'%Y-%m') month,
SUM(amount_paid)
FROM payments
GROUP BY month;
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
## 🔑 Demo Login Credentials

| Role | Username | Password |
|------|----------|----------|
| Super Admin | admin | admin123 |
| Branch Admin | branch1 | branch123 |

---

## 📷 Dashboard Screenshots

<img width="1885" height="857" alt="image" src="https://github.com/user-attachments/assets/13377584-efde-43c3-9c31-3335cbad46bb" />
Main analytics dashboard showing KPIs, trends and payment distribution.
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
## ⭐ Key Highlights

This project demonstrates:

* Role-based data filtering (Super Admin vs Branch Admin)
* Real-time SQL analytics inside Streamlit
* Automated financial consistency using MySQL Trigger
* End-to-End Data Pipeline (DB → Python → Dashboard)

---
## 🚀 Future Improvements

• Deploy dashboard on Streamlit Cloud / Render  
• Add export to Excel/PDF reports  
• Add customer analytics module  
• Add forecasting using Machine Learning  
• Implement password hashing & authentication security

---

## 👨‍💻 Author

**Kalairaj K**
Data Science Learner | Python | SQL | Analytics

---
