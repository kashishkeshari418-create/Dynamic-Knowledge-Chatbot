import os
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from datetime import datetime

# -----------------------------
# Create models folder
# -----------------------------
os.makedirs("models", exist_ok=True)

# -----------------------------
# Load Existing Knowledge Base
# -----------------------------
knowledge = pd.read_csv("knowledge_base/knowledge.csv")

# -----------------------------
# Load New Knowledge
# -----------------------------
new_data = pd.read_csv("updates/new_knowledge.csv")

# -----------------------------
# Merge Both DataFrames
# -----------------------------
updated_data = pd.concat(
    [knowledge, new_data],
    ignore_index=True
)

# -----------------------------
# Remove Duplicate Questions
# -----------------------------
updated_data.drop_duplicates(
    subset="Question",
    inplace=True
)

# -----------------------------
# Save Updated Knowledge Base
# -----------------------------
updated_data.to_csv(
    "knowledge_base/knowledge.csv",
    index=False
)

# -----------------------------
# Create TF-IDF Vector Database
# -----------------------------
vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(
    updated_data["Question"]
)

# -----------------------------
# Save Models
# -----------------------------
joblib.dump(
    vectorizer,
    "models/vectorizer.pkl"
)

joblib.dump(
    question_vectors,
    "models/question_vectors.pkl"
)

joblib.dump(
    updated_data,
    "models/knowledge_base.pkl"
)

print("✅ Knowledge Base Updated Successfully")
print("✅ Vector Database Updated Successfully")


# =============== Save the Actual Update Time =============== 


# Save last update time
with open("models/last_update.txt", "w") as f:
    f.write(datetime.now().strftime("%d-%m-%Y %H:%M:%S"))