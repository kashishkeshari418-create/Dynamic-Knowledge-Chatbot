import streamlit as st
import pandas as pd
import joblib
import subprocess
import os
from datetime import datetime

import matplotlib.pyplot as plt

from sklearn.metrics.pairwise import cosine_similarity

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Dynamic Knowledge Base Chatbot",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# Load Models
# --------------------------------------------------

vectorizer = joblib.load("models/vectorizer.pkl")
question_vectors = joblib.load("models/question_vectors.pkl")
knowledge = joblib.load("models/knowledge_base.pkl")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("⚙ Knowledge Base")

uploaded_file = st.sidebar.file_uploader(
    "Upload New Knowledge (.csv)",
    type=["csv"]
)

if uploaded_file is not None:

    new_df = pd.read_csv(uploaded_file)

    os.makedirs("updates", exist_ok=True)

    new_df.to_csv(
        "updates/new_knowledge.csv",
        index=False
    )

    st.sidebar.success("New Knowledge Uploaded")

    if st.sidebar.button("Update Vector Database"):

        subprocess.run(
            ["python", "update_database.py"]
        )

        st.sidebar.success(
            "Vector Database Updated Successfully"
        )

        st.rerun()

# --------------------------------------------------
# Tabs
# --------------------------------------------------

tab1, tab2 = st.tabs(
    [
        "🤖 Chatbot",
        "📊 Dashboard"
    ]
)

# ==================================================
# CHATBOT
# ==================================================

with tab1:

    st.title("🤖 Dynamic Knowledge Chatbot")

    st.write(
        "Ask any question from the knowledge base."
    )

    question = st.text_input(
        "Enter your Question"
    )

    if st.button("Get Answer"):

        if question == "":

            st.warning(
                "Please enter a question."
            )

        else:

            query_vector = vectorizer.transform(
                [question]
            )

            similarity = cosine_similarity(
                query_vector,
                question_vectors
            )

            index = similarity.argmax()

            score = similarity[0][index]

            if score < 0.30:

                st.error(
                    "Sorry! I don't have information about this topic.\n\nUpload a new knowledge file and update the database."
                )

            else:

                st.success("Answer Found")

                st.subheader("Answer")

                st.info(
                    knowledge.iloc[index]["Answer"]
                )

                st.subheader("Confidence")

                st.progress(float(score))

                st.write(
                    f"Similarity Score : {score:.2%}"
                )

                st.caption(
                    f"Last Search : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
                )


# ==================================================
# DASHBOARD
# ==================================================

with tab2:

    st.title("📊 Knowledge Base Dashboard")

    # Load latest knowledge base
    knowledge_df = pd.read_csv("knowledge_base/knowledge.csv")

    # -----------------------------
    # Metrics
    # -----------------------------
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Questions",
        len(knowledge_df)
    )

    col2.metric(
        "Total Categories",
        knowledge_df["Category"].nunique()
    )

    col3.metric(
        "Total Answers",
        len(knowledge_df["Answer"])
    )

    st.divider()

    # -----------------------------
    # Preview
    # -----------------------------
    st.subheader("📋 Knowledge Base Preview")

    st.dataframe(
        knowledge_df,
        use_container_width=True
    )

    st.divider()

    # -----------------------------
    # Category Distribution
    # -----------------------------
    st.subheader("📊 Category Distribution")

    fig, ax = plt.subplots(figsize=(7,4))

    knowledge_df["Category"].value_counts().plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Category")
    ax.set_ylabel("Count")

    st.pyplot(fig)

    # -----------------------------
    # Pie Chart
    # -----------------------------
    st.subheader("🥧 Category Percentage")

    fig2, ax2 = plt.subplots(figsize=(6,6))

    knowledge_df["Category"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax2
    )

    ax2.set_ylabel("")

    st.pyplot(fig2)

    st.divider()

    # -----------------------------
    # Dataset Statistics
    # -----------------------------
    st.subheader("📈 Dataset Statistics")

    st.write(
        knowledge_df.describe(include="all")
    )

    st.divider()

    # -----------------------------
    # Download Knowledge Base
    # -----------------------------
    st.subheader("⬇ Download Updated Knowledge Base")

    csv = knowledge_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="updated_knowledge_base.csv",
        mime="text/csv"
    )

    st.divider()

# -----------------------------
# Show Actual Update Time in Dashboard
# -----------------------------


if os.path.exists("models/last_update.txt"):

    with open("models/last_update.txt", "r") as f:

        last_update = f.read()

    st.success(f"Last Knowledge Base Update : {last_update}")

else:

    st.warning("Knowledge Base has not been updated yet.")