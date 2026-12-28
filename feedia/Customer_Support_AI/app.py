
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from datetime import datetime
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Feedia | Customer Intelligence",
    page_icon="F",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. DATABASE CONNECTION
# ==========================================

DB_PATH = Path(__file__).parent / "customers.db"

conn = sqlite3.connect(
    str(DB_PATH),
    check_same_thread=False
)

conn.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer TEXT NOT NULL,
    complaint TEXT NOT NULL,
    sentiment TEXT NOT NULL,
    date TEXT
)
""")

# Automatically fix older databases
columns = [
    column[1]
    for column in conn.execute(
        "PRAGMA table_info(complaints)"
    ).fetchall()
]

if "date" not in columns:
    conn.execute(
        "ALTER TABLE complaints ADD COLUMN date TEXT"
    )

    conn.execute("""
        UPDATE complaints
        SET date = ?
        WHERE date IS NULL
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))

conn.commit()


def get_data():
    return pd.read_sql_query(
        "SELECT * FROM complaints ORDER BY id DESC",
        conn
    )

# ==========================================
# 3. SENTIMENT ANALYSIS
# ==========================================

positive_words = [
    "good", "great", "excellent", "happy",
    "helpful", "satisfied", "love", "best",
    "amazing", "fast", "wonderful", "perfect",
    "friendly", "appreciate", "awesome"
]

negative_words = [
    "bad", "poor", "delay", "late",
    "angry", "worst", "broken", "problem",
    "issue", "unhappy", "terrible",
    "not helpful", "disappointed", "slow",
    "rude", "refund", "damaged"
]


def analyze_sentiment(text):
    text = text.lower()

    positive_count = sum(
        word in text for word in positive_words
    )

    negative_count = sum(
        word in text for word in negative_words
    )

    if positive_count > negative_count:
        return "Positive"

    elif negative_count > positive_count:
        return "Negative"

    return "Neutral"

# ==========================================
# 4. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #FFFFFF !important;
    color: #000000 !important;
}

[data-testid="stHeader"] {
    background-color: #FFFFFF !important;
}

/* Main text */
.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp li {
    color: #000000;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #F3EEF8 !important;
    border-right: 1px solid #E2DCEB;
}

[data-testid="stSidebar"] * {
    color: #000000 !important;
}

/* Sidebar branding */
.sidebar-brand {
    font-size: 29px;
    font-weight: 700;
    color: #000000;
    margin-bottom: 5px;
}

.sidebar-subtitle {
    font-size: 11px;
    color: #444444;
    letter-spacing: 1px;
}

/* Hero section */
.hero {
    background-color: #F3EEF8;
    padding: 30px;
    border-radius: 12px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #000000 !important;
}

.hero p {
    color: #333333 !important;
}

/* Feature cards */
.card {
    background-color: #FFFFFF;
    border: 1px solid #E3E5EA;
    border-radius: 12px;
    padding: 22px;
    min-height: 150px;
}

.card h3,
.card p {
    color: #000000 !important;
}

/* Custom information boxes */
.custom-info {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #D8DDE5;
    border-radius: 9px;
    padding: 14px 18px;
    margin: 10px 0;
}

/* Metrics */
div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E3E5EA;
    border-radius: 10px;
    padding: 18px;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #000000 !important;
}

/* ==========================================
   INPUT BOX TEXT VISIBILITY FIX
   ========================================== */

/* Text input */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    border: 1px solid #999999 !important;
    caret-color: #000000 !important;
}

/* Text area */
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    border: 1px solid #999999 !important;
    caret-color: #000000 !important;
}

/* Placeholder text */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
    opacity: 1 !important;
}

/* Input labels */
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stRadio label {
    color: #000000 !important;
}

/* Dropdown box */
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border-color: #999999 !important;
}

/* Selected dropdown text */
.stSelectbox div[data-baseweb="select"] * {
    color: #000000 !important;
}

/* Dropdown menu */
div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="popover"] *,
div[data-baseweb="menu"] *,
ul[data-baseweb="menu"] * {
    color: #000000 !important;
}

/* Dropdown options */
li[role="option"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
}

li[role="option"]:hover {
    background-color: #F3EEF8 !important;
    color: #000000 !important;
}

/* Radio buttons */
.stRadio div[role="radiogroup"] label {
    color: #000000 !important;
}

/* Date and number inputs */
.stDateInput input,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #333333 !important;
    border-radius: 7px !important;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #F1EEF5 !important;
    color: #000000 !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
}

/* Sentiment labels */
.sentiment-positive {
    background: #D8EEDC;
    color: #176B2C !important;
    padding: 5px 12px;
    border-radius: 6px;
    font-weight: bold;
}

.sentiment-negative {
    background: #F6DADA;
    color: #A32222 !important;
    padding: 5px 12px;
    border-radius: 6px;
    font-weight: bold;
}

.sentiment-neutral {
    background: #FFF0C2;
    color: #8A6500 !important;
    padding: 5px 12px;
    border-radius: 6px;
    font-weight: bold;
}

/* Footer */
.footer {
    text-align: center;
    padding: 25px;
    color: #555555;
    font-size: 13px;
}

hr {
    border-color: #E3E5EA !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
        <div class="sidebar-brand">Feedia</div>
        <div class="sidebar-subtitle">
            CUSTOMER INTELLIGENCE PLATFORM
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "Home",
            "Submit Complaint",
            "Analytics",
            "Customer Records"
        ],
        key="main_page_navigation",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### About Feedia")

    st.write(
        "Smart customer insights, complaint "
        "management and business analytics."
    )

    st.caption("Powered by Python and Streamlit")

# ==========================================
# 6. LOAD CUSTOMER DATA
# ==========================================

df = get_data()

total = len(df)

positive = len(
    df[df["sentiment"] == "Positive"]
)

negative = len(
    df[df["sentiment"] == "Negative"]
)

neutral = len(
    df[df["sentiment"] == "Neutral"]
)

# ==========================================
# 7. HOME PAGE
# ==========================================

if page == "Home":

    st.markdown("""
        <div class="hero">
            <h1>Welcome to Feedia</h1>
            <p>
                Your intelligent customer complaint
                management and business insights platform.
                Understand customer experiences and make
                better business decisions.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.subheader("Business Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Complaints", total)
    c2.metric("Negative Feedback", negative)
    c3.metric("Positive Feedback", positive)
    c4.metric("Neutral Feedback", neutral)

    st.divider()

    st.subheader("Recent Customer Activity")

    if total == 0:

        st.markdown("""
            <div class="custom-info">
                No customer records available.
                Submit your first complaint!
            </div>
        """, unsafe_allow_html=True)

    else:

        st.dataframe(
            df.head(5),
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.subheader("Platform Features")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
            <div class="card">
                <h3>Complaint Management</h3>
                <p>
                    Collect and manage customer complaints
                    efficiently in one place.
                </p>
            </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
            <div class="card">
                <h3>Sentiment Analysis</h3>
                <p>
                    Identify positive, negative and
                    neutral customer feedback.
                </p>
            </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
            <div class="card">
                <h3>Business Analytics</h3>
                <p>
                    Understand customer trends and
                    improve business performance.
                </p>
            </div>
        """, unsafe_allow_html=True)

# ==========================================
# 8. SUBMIT COMPLAINT PAGE
# ==========================================

elif page == "Submit Complaint":

    st.title("Customer Complaint Center")

    st.caption(
        "Submit customer feedback and analyse complaints."
    )

    st.divider()

    with st.form("complaint_form"):

        st.subheader("Customer Information")

        customer = st.text_input(
            "Customer Name",
            placeholder="Enter customer name"
        )

        complaint = st.text_area(
            "Customer Complaint",
            placeholder="Describe the customer's issue...",
            height=150
        )

        submitted = st.form_submit_button(
            "Submit Complaint",
            use_container_width=True
        )

        if submitted:

            if not customer.strip() or not complaint.strip():

                st.error(
                    "Please enter both customer name and complaint."
                )

            else:

                sentiment = analyze_sentiment(complaint)

                conn.execute(
                    """
                    INSERT INTO complaints
                    (customer, complaint, sentiment, date)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        customer.strip(),
                        complaint.strip(),
                        sentiment,
                        datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        )
                    )
                )

                conn.commit()

                st.success(
                    "Complaint submitted successfully!"
                )

                st.write("Customer:", customer)

                if sentiment == "Positive":
                    st.markdown(
                        '<span class="sentiment-positive">Positive</span>',
                        unsafe_allow_html=True
                    )

                elif sentiment == "Negative":
                    st.markdown(
                        '<span class="sentiment-negative">Negative</span>',
                        unsafe_allow_html=True
                    )

                else:
                    st.markdown(
                        '<span class="sentiment-neutral">Neutral</span>',
                        unsafe_allow_html=True
                    )

                st.rerun()

# ==========================================
# 9. ANALYTICS PAGE
# ==========================================

elif page == "Analytics":

    st.title("Business Analytics")

    st.caption(
        "Explore customer feedback and complaint trends."
    )

    st.divider()

    if total == 0:

        st.markdown("""
            <div class="custom-info">
                No complaint data available.
                Submit complaints first to view analytics.
            </div>
        """, unsafe_allow_html=True)

    else:

        st.subheader("Customer Feedback Overview")

        c1, c2, c3 = st.columns(3)

        c1.metric("Positive Feedback", positive)
        c2.metric("Negative Feedback", negative)
        c3.metric("Neutral Feedback", neutral)

        st.divider()

        sentiment_df = pd.DataFrame({
            "Sentiment": [
                "Positive",
                "Negative",
                "Neutral"
            ],
            "Count": [
                positive,
                negative,
                neutral
            ]
        })

        colors = {
            "Positive": "#4CAF50",
            "Negative": "#E53935",
            "Neutral": "#FBC02D"
        }

        chart1, chart2 = st.columns(2)

        with chart1:

            st.subheader("Sentiment Distribution")

            fig = px.pie(
                sentiment_df,
                names="Sentiment",
                values="Count",
                hole=0.55,
                color="Sentiment",
                color_discrete_map=colors
            )

            fig.update_traces(
                textposition="inside",
                textinfo="label+percent"
            )

            fig.update_layout(
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF",
                font_color="#000000"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with chart2:

            st.subheader("Feedback Comparison")

            fig2 = px.bar(
                sentiment_df,
                x="Sentiment",
                y="Count",
                color="Sentiment",
                color_discrete_map=colors,
                text="Count"
            )

            fig2.update_traces(
                textposition="outside"
            )

            fig2.update_layout(
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF",
                font_color="#000000",
                showlegend=False,
                xaxis_title="Sentiment",
                yaxis_title="Number of Complaints"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        st.divider()

        st.subheader("Customer Feedback Details")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

# ==========================================
# 10. CUSTOMER RECORDS PAGE
# ==========================================

elif page == "Customer Records":

    st.title("Customer Records")

    st.caption(
        "Search, filter and download customer complaint records."
    )

    st.divider()

    if total == 0:

        st.markdown("""
            <div class="custom-info">
                No customer records available yet.
            </div>
        """, unsafe_allow_html=True)

    else:

        search = st.text_input(
            "Search Customer",
            placeholder="Enter customer name..."
        )

        filtered = df[
            df["customer"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

        sentiment_filter = st.selectbox(
            "Filter by Sentiment",
            [
                "All",
                "Positive",
                "Negative",
                "Neutral"
            ],
            key="records_sentiment_filter"
        )

        if sentiment_filter != "All":

            filtered = filtered[
                filtered["sentiment"] == sentiment_filter
            ]

        st.write(
            f"Showing {len(filtered)} records"
        )

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        csv = filtered.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Customer Records",
            data=csv,
            file_name="feedia_customer_records.csv",
            mime="text/csv"
        )

# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.markdown("""
    <div class="footer">
        © 2026 Feedia | Customer Intelligence Platform
        <br>
        Smart Insights. Better Customer Experiences.
    </div>
""", unsafe_allow_html=True)
