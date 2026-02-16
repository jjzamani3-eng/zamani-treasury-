import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import random
import string

st.set_page_config(page_title="JJ ZAMANI | Treasury", page_icon="💼", layout="wide")

if 'converted' not in st.session_state:
    st.session_state.converted = False
if 'current_balance' not in st.session_state:
    st.session_state.current_balance = 175.00

st.markdown("""
    <style>
    .main { background-color: #f8f9fc; }
    .stMetric { background-color: #ffffff; padding: 20px; border-radius: 12px; border: 1px solid #e3e6f0; }
    .account-header { background: #1a202c; padding: 25px; border-radius: 15px; color: white; margin-bottom: 25px; border-left: 5px solid #ecc94b; }
    .receipt-box { background: white; padding: 20px; border: 2px solid #1a202c; border-radius: 10px; font-family: 'Courier New', monospace; color: black; margin-bottom: 20px;}
    .audit-card { background: #fff5f5; border: 1px solid #feb2b2; padding: 15px; border-radius: 10px; color: #2d3748; margin-top: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.markdown(f"""
    <div class="account-header">
        <h1 style='margin:0; font-size:26px;'>Global Treasury Management</h1>
        <p style='margin:0; opacity:0.8;'>Principal Account: <b>JJ ZAMANI</b> | Clearance: Level 4 Security</p>
    </div>
    """, unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
m1.metric("Gross Revenue", "$1,980.00")

with m2:
    st.write("**VAT Audit**")
    if st.button("📊 Trace: Oct - Jan", use_container_width=True):
        st.markdown("""
        <div class="audit-card">
            <strong>Fiscal Audit Report:</strong><br>
            Oct 2025: -$451.25 | Nov 2025: -$451.25<br>
            Dec 2025: -$451.25 | Jan 2026: -$451.25<br>
            <hr>
            <strong>Total Deductions: -$1,805.00</strong>
        </div>
        """, unsafe_allow_html=True)
        
m3.metric("Available Balance", f"${st.session_state.current_balance:,.2f}")

st.divider()
st.write("### 🎁 Fund External Claim Link")
amt_to_link = st.number_input("Amount to Transfer (Fake)", min_value=0.0, max_value=st.session_state.current_balance)
if st.button("Activate & Generate External Link", type="primary"):
    if amt_to_link > 0:
        st.session_state.current_balance -= amt_to_link
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
        # Replace the URL below with your second Netlify URL once deployed
        st.info(f"Link Active: https://your-claim-site.netlify.app/?ref={code}&amt={amt_to_link}")
        st.rerun()

st.sidebar.header("JJ ZAMANI - Controls")
with st.sidebar.expander("💎 Locked Reward Points"):
    if not st.session_state.converted:
        st.write("Value: $105.00")
        if st.sidebar.button("Claim & Convert"):
            st.session_state.converted = True
            st.session_state.current_balance += 105.00
            st.rerun()
    else:
        st.sidebar.success("Converted (+$105.00)")

st.sidebar.divider()
search_query = st.sidebar.text_input("🔍 Search History", "")

@st.cache_data 
def generate_data():
    start_date = datetime(2025, 10, 1)
    end_date = datetime.now()
    delta = (end_date - start_date).days
    names = ["Adebayo Chenier", "Sarah Jenkins (UK)", "Chukwuma Okoro", "Liam O'Connor (Ireland)"]
    payment_dates = {"2025-10-15": 420.0, "2025-11-20": 420.0, "2025-12-10": 420.0, "2026-01-22": 420.0}
    all_rows = []
    for i in range(delta + 1):
        current_day = start_date + timedelta(days=i)
        curr_str = current_day.strftime('%Y-%m-%d')
        if curr_str == "2026-02-09":
            client, amt, desc = "Francis Kylian", 300.00, "Project Settlement"
        elif curr_str in payment_dates:
            client, amt, desc = random.choice(names), payment_dates[curr_str], "Tier-1 Retainer"
        else:
            client, amt, desc = random.choice(names), 0.00, "System Sync"
        all_rows.append({"Date": curr_str, "Client": client, "Description": desc, "Amount": amt, "Ref": f"ZMN-{random.randint(1000, 9999)}"})
    return pd.DataFrame(all_rows).sort_values(by="Date", ascending=False)

df = generate_data()
st.divider()
st.write("### Business Activity Ledger")

col_h1, col_h2, col_h3, col_h4 = st.columns([1, 2, 2, 1])
col_h1.write("**Date**")
col_h2.write("**Client**")
col_h3.write("**Description**")
col_h4.write("**Amount**")

filtered_df = df[df['Client'].str.contains(search_query, case=False)]
for idx, row in filtered_df.iterrows():
    c1, c2, c3, c4 = st.columns([1, 2, 2, 1])
    c1.text(row['Date'])
    c2.text(row['Client'])
    c3.text(row['Description'])
    
    if row['Amount'] > 0:
        if c4.button(f"${row['Amount']:.2f}", key=f"btn_{row['Ref']}"):
            st.markdown(f"""
            <div class="receipt-box">
                <h3 style="text-align:center;">OFFICIAL RECEIPT</h3>
                <hr>
                <strong>ACCOUNT:</strong> JJ ZAMANI<br>
                <strong>SENDER:</strong> {row['Client']}<br>
                <strong>DATE:</strong> {row['Date']}<br>
                <strong>REF:</strong> {row['Ref']}<br>
                <strong>AMOUNT:</strong> ${row['Amount']:.2f}<br>
                <hr>
                <p style="font-size:10px; text-align:center;">Digital Statement Verified</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        c4.text(f"${row['Amount']:.2f}")