import streamlit as st
from ollama import chat
import pandas as pd
import plotly.express as px
import sqlite3
from datetime import datetime
import hashlib


def compute_ticket_hash(ticket_text: str) -> str:
    normalized = (ticket_text or "").strip()
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


# -------------------------------
# Database Connection
# -------------------------------

conn = sqlite3.connect("tickets.db", check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    ticket TEXT,

    ticket_hash TEXT UNIQUE,

    category TEXT,

    priority TEXT,

    sentiment TEXT,

    team TEXT,

    response TEXT,

    time TEXT

)
""")

conn.commit()


st.set_page_config(page_title="AI Ticket Triage Agent", page_icon="🎫")

st.markdown("""
# 🎫 AI Ticket Triage Agent

### AI-Powered Support Operations Dashboard
""")

# -------------------------------
# Load Tickets from Database
# -------------------------------


def load_tickets():

    cursor.execute("""
        SELECT
            ticket,
            category,
            priority,
            sentiment,
            team,
            response,
            time
        FROM tickets
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    history = []

    for row in rows:
        history.append(
            {
                "ticket": row[0],
                "category": row[1],
                "priority": row[2],
                "sentiment": row[3],
                "team": row[4],
                "response": row[5],
                "time": row[6],
            }
        )

    return history


# -------------------------------
# Sidebar Navigation
# -------------------------------

st.sidebar.title("🎫 Navigation")

page = st.sidebar.radio("Go To", ["Dashboard", "History", "Analytics"])
st.markdown(
    """
<style>

.block-container {
    padding-top: 3rem;
    max-width: 1200px;
}

[data-testid="metric-container"] {
    background-color: #1f2937;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #374151;
}

</style>
""",
    unsafe_allow_html=True,
)
# -------------------------------
# History Storage
# -------------------------------

if "history" not in st.session_state:
    st.session_state.history = load_tickets()


# -------------------------------
# Parser
# -------------------------------


def parse_result(text):

    result = {
        "Category": "",
        "Priority": "",
        "Sentiment": "",
        "Assigned Team": "",
        "Suggested Response": "",
    }

    lines = text.split("\n")

    for line in lines:

        if ":" in line:

            key, value = line.split(":", 1)

            key = key.strip()
            value = value.strip()

            if key in result:
                result[key] = value

    return result


# -------------------------------
# Dashboard
# -------------------------------

if page == "Dashboard":

    st.markdown("---")

    ticket = st.text_area("Enter Support Ticket")

    if st.button("Analyze Ticket"):

        # Prevent duplicate inserts on double-click.
        if st.session_state.get("is_processing"):
            st.info("⏳ Ticket analysis already in progress...")
            st.stop()

        ticket_text = (ticket or "").strip()
        if not ticket_text:
            st.warning("⚠️ Please enter a support ticket.")
            st.stop()

        st.session_state.is_processing = True

        try:

            prompt = f"""
    Analyze this support ticket.

    Ticket:
    {ticket_text}

    Return EXACTLY in this format:

    Category: Billing | Technical | Login | Bug | Feature Request

    Priority: Low | Medium | High | Urgent

    Sentiment: Positive | Neutral | Negative

    Assigned Team: Backend | Frontend | Database | DevOps | Support

    Suggested Response: one short professional response

    Output only the fields above.
    No explanations.
    No reasoning.
    No extra text.
    """

            with st.spinner("🤖 Analyzing ticket..."):

                response = chat(
                    model="phi3",
                    messages=[
                        {
                            "role": "system",
                            "content": """
    You are a support ticket classification engine.

    Rules:

    1. Return ONLY:
    Category
    Priority
    Sentiment
    Assigned Team
    Suggested Response

    2. Do NOT explain reasoning.

    3. Do NOT repeat ticket.

    4. Every field must be on a new line.

    Example:

    Category: Billing
    Priority: High
    Sentiment: Negative
    Assigned Team: Support
    Suggested Response: We apologize for the inconvenience and are investigating the issue.
    """,
                        },
                        {"role": "user", "content": prompt},
                    ],
                )

                result = response["message"]["content"]
                parsed = parse_result(result)

                st.subheader("📊 Ticket Analysis")

                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Category", parsed["Category"])
                with col2:
                    priority = parsed["Priority"]
                    if priority == "Urgent":
                        st.error("🚨 Urgent")
                    elif priority == "High":
                        st.warning("⚠️ High")
                    elif priority == "Medium":
                        st.info("🔵 Medium")
                    else:
                        st.success("✅ Low")

                col3, col4 = st.columns(2)
                with col3:
                    st.metric("Sentiment", parsed["Sentiment"])
                with col4:
                    st.metric("Assigned Team", parsed["Assigned Team"])

                st.subheader("💬 Suggested Response")
                st.info(parsed["Suggested Response"])

                cursor.execute(
                    """
                    INSERT OR IGNORE INTO tickets
                    (
                        ticket,
                        ticket_hash,
                        category,
                        priority,
                        sentiment,
                        team,
                        response,
                        time
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        ticket_text,
                        compute_ticket_hash(ticket_text),
                        parsed["Category"],
                        parsed["Priority"],
                        parsed["Sentiment"],
                        parsed["Assigned Team"],
                        parsed["Suggested Response"],
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    ),
                )

                conn.commit()
                st.session_state.history = load_tickets()
                st.success("✅ Ticket analyzed successfully!")

        finally:
            st.session_state.is_processing = False


# -------------------------------
# History Section
# -------------------------------


if page == "History":

    st.markdown("---")

    if not st.session_state.history:
        st.info("No tickets available yet.")
    else:
        if st.button("🗑 Clear History"):
            cursor.execute("DELETE FROM tickets")

        conn.commit()

        st.session_state.history = load_tickets()

        st.success("History cleared successfully!")

        st.rerun()

    search = st.text_input("🔍 Search Tickets", key="ticket_search")

    categories = ["All"]

    if st.session_state.history:

        categories.extend(
            list(pd.DataFrame(st.session_state.history)["category"].unique())
        )

    selected_category = st.selectbox(
        "Filter by Category", categories, key="category_filter"
    )

    filtered_history = []

    for item in st.session_state.history:

        search_match = search.lower() in item["ticket"].lower() if search else True

        category_match = (
            selected_category == "All" or item["category"] == selected_category
        )

        if search_match and category_match:
            filtered_history.append(item)

    st.subheader("📜 Ticket History")

    for item in reversed(filtered_history):

        with st.expander(item["ticket"][:60]):

            st.write("🎫 Ticket")
            st.write(item["ticket"])

            st.write("**Category:**", item["category"])
            st.write("**Priority:**", item["priority"])
            st.write("**Sentiment:**", item["sentiment"])
            st.write("**Assigned Team:**", item["team"])

            st.write("**Suggested Response:**")
            st.write(item["response"])
    # -------------------------------
    # CSV Export
    # -------------------------------

    if st.session_state.history:

        df = pd.DataFrame(st.session_state.history)

        csv = df.to_csv(index=False)

        st.download_button(
            label="📥 Download Ticket History CSV",
            data=csv,
            file_name="ticket_history.csv",
            mime="text/csv",
        )

# -------------------------------
# Analytics Dashboard
# -------------------------------

if page == "Analytics":

    if not st.session_state.history:
        st.info("No tickets available yet.")
    else:
        st.markdown("---")

        st.subheader("📊 Ticket Analytics")

        df = pd.DataFrame(st.session_state.history)

        # -------------------------------
        # Ticket Records Table
        # -------------------------------

        st.subheader("📋 Ticket Records")

        display_df = df.copy()

        display_df["ticket"] = display_df["ticket"].str.slice(0, 60) + "..."

        display_df = display_df[
            [
                "ticket",
                "category",
                "priority",
                "sentiment",
                "team",
            ]
        ]

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
        )

        # -------------------------------
        # KPI Cards
        # -------------------------------

        st.subheader("📈 Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Tickets", len(df))

        with col2:
            st.metric("Support Teams", df["team"].nunique())

        with col3:
            st.metric(
                "Negative Tickets",
                len(df[df["sentiment"] == "Negative"]),
            )

        with col4:
            st.metric(
                "High/Urgent Tickets", len(df[df["priority"].isin(["High", "Urgent"])])
            )

        # -------------------------------
        # Category Pie Chart
        # -------------------------------

        category_counts = df["category"].value_counts().reset_index()

        category_counts.columns = ["Category", "Count"]

        fig = px.pie(
            category_counts,
            values="Count",
            names="Category",
            title="Ticket Categories Distribution",
            hole=0.6,
        )
        # -------------------------------
        # Priority Distribution
        # -------------------------------

        priority_order = [
            "Low",
            "Medium",
            "High",
            "Urgent",
        ]

        priority_counts = df["priority"].value_counts().reset_index()

        priority_counts.columns = ["Priority", "Count"]

        priority_counts["Priority"] = pd.Categorical(
            priority_counts["Priority"],
            categories=priority_order,
            ordered=True,
        )

        priority_counts = priority_counts.sort_values("Priority")

        fig2 = px.bar(
            priority_counts,
            x="Priority",
            y="Count",
            color="Priority",
            title="Priority Distribution",
        )

        # -------------------------------
        # Charts Side by Side
        # -------------------------------

        chart1, chart2 = st.columns(2)

        with chart1:
            st.plotly_chart(fig, use_container_width=True)

        with chart2:
            st.plotly_chart(fig2, use_container_width=True)

        # -------------------------------
        # Ticket Trend (below charts)
        # -------------------------------

        st.subheader("📈 Ticket Trend")

        df["time"] = pd.to_datetime(df["time"], errors="coerce")
        df = df.dropna(subset=["time"])

        trend = df.groupby(df["time"].dt.date).size().reset_index(name="Tickets")

        fig3 = px.line(
            trend, x="time", y="Tickets", markers=True, title="Tickets Over Time"
        )

        st.plotly_chart(fig3, use_container_width=True)

# -------------------------------
# Cleanup
# -------------------------------

# NOTE: Do not close a global SQLite connection in a Streamlit app.
# Streamlit re-runs the script on every interaction; keeping the connection open
# avoids errors from using a closed cursor across reruns.
# conn.close()
