# 🤖 Dynamic Knowledge Base Chatbot

## 📌 Project Overview

The Dynamic Knowledge Base Chatbot is an AI-powered chatbot that can automatically expand its knowledge base with new information. It periodically updates its vector database and provides accurate responses using TF-IDF Vectorization and Cosine Similarity.

---

## 🚀 Features

- Dynamic Knowledge Base
- Upload New Knowledge (CSV)
- Automatic Vector Database Update
- TF-IDF Vectorization
- Cosine Similarity Search
- Automatic File Detection
- Unknown Question Handling
- Interactive Streamlit UI
- Dashboard with Statistics
- Category Distribution Charts
- Download Updated Knowledge Base
- Last Update Timestamp

---

## 📂 Project Structure

```
Task-3_Dynamic-Knowledge-Chatbot/

│── knowledge_base/
│     └── knowledge.csv

│── updates/
│     └── new_knowledge.csv

│── models/
│     ├── vectorizer.pkl
│     ├── question_vectors.pkl
│     ├── knowledge_base.pkl
│     └── last_update.txt

│── final_app.py
│── update_database.py
│── auto_update.py
│── requirements.txt
│── README.md
```

---

## 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib
- Matplotlib

---

## ⚙ Working

1. Load the existing knowledge base.
2. Upload new CSV files containing questions and answers.
3. Merge new knowledge with the existing database.
4. Remove duplicate questions.
5. Rebuild the TF-IDF vector database.
6. Save updated models.
7. Answer user queries using Cosine Similarity.
8. Automatically detect new files and update the database.

---

## ▶ How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Update Knowledge Base

```bash
python update_database.py
```

### Start Auto Update Service

```bash
python auto_update.py
```

### Run Chatbot

```bash
streamlit run final_app.py
```

---

## 📊 Output

- AI Chatbot
- Dynamic Knowledge Base
- Automatic Vector Database Updates
- Dashboard
- Category Charts
- Download Updated Knowledge Base

---

## 📌 Future Improvements

- Support PDF and DOCX knowledge sources
- Integration with APIs
- Online Knowledge Synchronization
- FAISS or ChromaDB Vector Database
- LLM Integration (Gemini/OpenAI)
- Multi-language Support

---

## 👨‍💻 Author

**Kashish Keshari**

B.Tech CSE Student

Dynamic Knowledge Base Chatbot Internship Project