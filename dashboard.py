import streamlit as st
import pandas as pd
import plotly.express as px
from sales_service import *
from queries import *

# ================= PAGE CONFIG =================
st.set_page_config(page_title="Sales Intelligence Hub", layout="wide")

# ================= PREMIUM CSS =================
st.markdown("""
<style>

/* ===== MAIN APP BACKGROUND ===== */
.stApp {
    background: linear-gradient(135deg, #eef2f7, #ffffff);
}

/* ===== KPI CARDS ===== */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.6);
    backdrop-filter: blur(10px);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(0,0,0,0.05);
    text-align: center;
    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
}

/* ===== SIDEBAR ===== */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0F2027, #203A43, #2C5364);
}

/* Sidebar text color */
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* ===== BUTTONS ===== */
.stButton > button {
    background: linear-gradient(90deg, #2E86C1, #5DADE2);
    color: white;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
    border: none;
}

/* Hover effect */
.stButton > button:hover {
    background: linear-gradient(90deg, #1B4F72, #3498DB);
}

/* ===== INPUT BOXES ===== */
.stTextInput input, .stNumberInput input {
    border-radius: 10px;
}

/* ===== HEADERS ===== */
h1, h2, h3 {
    color: #2E86C1;
}

</style>
""", unsafe_allow_html=True)

##############
# ================= LOGIN PAGE =================
def login_page():

    st.markdown("""
        <h1 style='text-align:center; color:#2E86C1;'>🚀 Sales Intelligence Hub</h1>
        <p style='text-align:center; color:gray;'>Secure Login Portal</p>
    """, unsafe_allow_html=True)

    st.subheader("🔐 Login")

    username = st.text_input("Username", key="login_username")
    password = st.text_input("Password", type="password", key="login_password")

    if st.button("Login", key="login_btn"):

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT role, branch_id
            FROM users
            WHERE username = %s AND password = %s
        """, (username, password))

        user = cur.fetchone()

        cur.close()
        conn.close()

        if user:
            st.session_state.logged_in = True
            st.session_state.role = user[0]
            st.session_state.branch_id = user[1]
            st.rerun()
        else:
            st.error("Invalid Credentials")

#################

def show_dashboard():

    role = st.session_state.role
    branch_id = st.session_state.branch_id

    # ================= SIDEBAR =================
    st.sidebar.markdown("## 🚀 Sales Hub")

    menu = st.sidebar.radio("", [
        "Dashboard",
        "Add Sale",
        "Add Payment",
        "Reports",
        "Insights",
        "SQL Queries"
    ])

    if st.sidebar.button("Logout"):
        st.session_state.clear()
        st.rerun()

    # ================= HEADER =================
    st.markdown("""
    <h1 style='text-align:center; color:#2E86C1;'>Sales Intelligence Hub</h1>
    <p style='text-align:center; color:gray;'>Enterprise Analytics Dashboard</p>
    """, unsafe_allow_html=True)

    st.write(f"👤 Role: **{role}**")

    # ================= DASHBOARD =================
    if menu == "Dashboard":

    # 🔐 KPIs ONLY FOR SUPER ADMIN
        if role == "Super Admin":
            col1, col2, col3 = st.columns(3)

            total_sales = get_total_sales()
            total_received = get_total_received()
            total_pending = get_total_pending()

            col1.metric("💰 Total Sales", f"₹ {total_sales}")
            col2.metric("💳 Received", f"₹ {total_received}")
            col3.metric("⏳ Pending", f"₹ {total_pending}")

            st.markdown("---")

    # 📊 Branch Chart (Visible for BOTH roles)
        if role == "Super Admin":
            data = get_branch_sales()
        else:
            data = get_admin_branch_chart(branch_id)

        df = pd.DataFrame(data, columns=["Branch","Sales"])

        fig = px.bar(
            df,
            x="Branch",
            y="Sales",
            title="Branch Performance",
            text_auto=True
        )

        st.plotly_chart(fig, use_container_width=True)

    # ================= ADD SALE =================
    elif menu == "Add Sale":

        st.subheader("➕ Create Sale")

        branch_list = [1,2,3,4,5,6,7,8]

        branch_input = (
            st.selectbox("Branch ID", branch_list)
            if role == "Super Admin"
            else branch_id
        )

        name = st.text_input("Customer Name")
        mobile = st.text_input("Mobile")
        product = st.text_input("Product")
        gross = st.number_input("Amount", min_value=0)

        if st.button("Create Sale"):
            if name and mobile and product and gross > 0:
                add_sale(branch_input, name, mobile, product, gross)
                st.success("Sale Added")
            else:
                st.warning("Fill all fields")

    # ================= ADD PAYMENT =================
    elif menu == "Add Payment":

        st.subheader("💳 Record Payment")

        sale_id = st.number_input("Sale ID", min_value=1)
        amount = st.number_input("Amount", min_value=0)
        method = st.selectbox("Method", ["Cash","UPI","Card","Bank"])

        if st.button("Submit"):
            if amount > 0:
                add_payment(sale_id, amount, method)
                st.success("Payment Added")

    # ================= REPORT =================
    elif menu == "Reports":

        st.subheader("📄 Sales Data")

        if role == "Super Admin":
            data = get_all_sales()
            cols = ["Sale ID","Branch","Product","Gross","Received","Pending","Status"]
        else:
            data = get_branch_sales_for_admin(branch_id)
            cols = ["Sale ID","Product","Gross","Received","Pending","Status"]

        df = pd.DataFrame(data)
        df.columns = cols
        st.dataframe(df, use_container_width=True)

    # ================= INSIGHTS =================
    elif menu == "Insights":

        st.subheader("📊 Analytics")

        # Payment Chart (ROLE BASED)
        pm = pd.DataFrame(
            payment_method_summary(role, branch_id),
            columns=["Method","Amount"]
        )
        fig = px.pie(pm, names="Method", values="Amount", title="Payment Distribution")
        st.plotly_chart(fig, use_container_width=True)

        # Monthly Trend (ROLE BASED)
        monthly = pd.DataFrame(
            monthly_sales(role, branch_id),
            columns=["Month","Sales"]
        )
        fig2 = px.line(monthly, x="Month", y="Sales", title="Monthly Trend")
        st.plotly_chart(fig2, use_container_width=True)

    # ================= SQL =================
    elif menu == "SQL Queries":

        st.subheader("🧠 SQL Analytics")

        query = st.selectbox("Select Query", [
            "Top Sales",
            "High Pending",
            "Monthly Trend"
        ])

        if query == "Top Sales":
            data = top_sales(role, branch_id)
            st.table(pd.DataFrame(data, columns=["Product","Amount"]))

        elif query == "High Pending":
            data = high_pending_sales(role, branch_id)
            st.table(pd.DataFrame(data, columns=["Product","Pending"]))

        elif query == "Monthly Trend":
            monthly = pd.DataFrame(
                monthly_sales(role, branch_id),
                columns=["Month","Sales"]
            )
            fig = px.line(monthly, x="Month", y="Sales")
            st.plotly_chart(fig)