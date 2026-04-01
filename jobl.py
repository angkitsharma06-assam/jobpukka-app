import streamlit as st
import sqlite3
import pandas as pd
import datetime
import plotly.express as px
import time

# --- 1. SETTINGS & ADVANCED UI ---
st.set_page_config(page_title="jobpukka Ultimate 🚀", page_icon="⭐", layout="wide")

st.markdown("""
    <style>
    /* Global Theme */
    .main { background: #050505; color: white; }
    
    /* Neon Glass Card */
    .ultimate-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(15px);
        border-radius: 30px;
        padding: 35px;
        border: 1px solid rgba(255, 215, 0, 0.3);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.8);
        margin-bottom: 25px;
    }
    
    /* Animations */
    @keyframes glow { 0% { box-shadow: 0 0 5px #FFD700; } 50% { box-shadow: 0 0 20px #FFD700; } 100% { box-shadow: 0 0 5px #FFD700; } }
    .premium-btn { animation: glow 2s infinite; }
    
    .stTabs [data-baseweb="tab-list"] { gap: 10px; background-color: transparent; }
    .stTabs [data-baseweb="tab"] { 
        height: 50px; white-space: pre-wrap; background-color: #1a1a1a; 
        border-radius: 10px; color: white; padding: 10px 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. DATABASE ARCHITECTURE ---
conn = sqlite3.connect('jobpukka_grand.db', check_same_thread=False)
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, title TEXT, company TEXT, salary TEXT, loc TEXT, cat TEXT, link TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS stats (clicks INTEGER, applications INTEGER)')

# --- 3. LOGIC & DATA INJECTION ---
def load_data():
    c.execute("SELECT * FROM jobs")
    return c.fetchall()

# --- 4. THE ULTIMATE HEADER ---
st.markdown("<h1 style='text-align: center; color: #FFD700;'>🚀 JOBPUKKA ULTIMATE</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 20px;'>The Only Job App You Will Ever Need</p>", unsafe_allow_html=True)

# --- 5. MAIN TABS (SAB KUCH ISMEIN HAI) ---
tab1, tab2, tab3, tab4, tab5 = st.tabs(["🎯 Job Finder", "📊 Analytics", "👑 VIP Membership", "🛠️ Admin Engine", "📞 Support"])

with tab1:
    st.markdown("### 🔍 AI-Powered Job Search")
    search = st.text_input("Search Roles (e.g. Manager, Chef, IT)")
    
    col1, col2, col3 = st.columns(3)
    jobs = load_data()
    
    for i, j in enumerate(jobs):
        if search.lower() in j[1].lower() or search == "":
            with col1 if i % 3 == 0 else col2 if i % 3 == 1 else col3:
                st.markdown(f"""
                <div class="ultimate-card">
                    <span style="background:#FFD700; color:black; padding:2px 8px; border-radius:5px; font-size:10px; font-weight:bold;">{j[5]}</span>
                    <h2 style="color:white; margin:10px 0;">{j[1]}</h2>
                    <p style="color:#FFD700; font-size:18px;"><b>{j[2]}</b></p>
                    <p style="opacity:0.8;">📍 {j[4]}</p>
                    <p style="color:#22c55e;">💰 {j[3]}</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button(f"Quick Apply for {j[1]}", key=f"apply_{j[0]}"):
                    st.toast(f"Applying to {j[2]}...", icon="🚀")
                    time.sleep(1)
                    st.success("Application Sent Successfully! 🎈")

with tab2:
    st.markdown("### 📈 Job Market Insights")
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Total Jobs Live", "5,432", "+210 today")
        df = pd.DataFrame({'Category': ['Hotels', 'Delivery', 'Tech', 'Sales'], 'Count': [45, 30, 20, 50]})
        fig = px.pie(df, values='Count', names='Category', title="Job Distribution", template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.metric("Successful Placements", "1,890", "+15% this week")
        line_df = pd.DataFrame({'Day': [1,2,3,4,5], 'Applications': [100, 150, 130, 200, 250]})
        fig2 = px.line(line_df, x='Day', y='Applications', title="Activity Growth", template="plotly_dark")
        st.plotly_chart(fig2, use_container_width=True)

with tab3:
    st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
    st.markdown("## 👑 VIP GOLD ACCESS")
    st.write("Get direct HR numbers and 100% placement guarantee.")
    st.image("https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=upi://pay?pa=YOURUPI@okaxis&pn=Koushik&am=999")
    st.markdown("<h3 class='premium-btn'>Pay ₹999 for Lifetime Access</h3>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tab4:
    st.markdown("### ⚙️ System Control Center")
    with st.expander("Add New Global Job"):
        t = st.text_input("Job Title")
        co = st.text_input("Company")
        sa = st.text_input("Salary")
        lo = st.text_input("Location")
        cat = st.selectbox("Category", ["Hospitality", "IT", "Blue Collar", "Sales"])
        if st.button("Push to Live Server"):
            c.execute("INSERT INTO jobs (title, company, salary, loc, cat) VALUES (?,?,?,?,?)", (t, co, sa, lo, cat))
            conn.commit()
            st.success("Database Updated!")

with tab5:
    st.markdown("### 📞 24/7 Human Support")
    st.write("Facing issues? Connect with our team instantly.")
    st.text_area("Write your problem here...")
    if st.button("Send Message"):
        st.info("Message sent to HQ. We will call you back in 5 minutes.")