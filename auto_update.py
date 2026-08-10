import schedule
import time
import subprocess
import os


# Function to update database
def update_database():
    print("Checking for new knowledge...")
    subprocess.run(["python", "update_database.py"])
    print("Knowledge Base Updated Successfully!")

# Run every 1 minute
schedule.every(1).minutes.do(update_database)

print("Auto Update Service Started...")

while True:
    schedule.run_pending()
    time.sleep(1)


# Automatic File Detection


WATCH_FOLDER = "updates"

print("🔄 Auto Update Service Started...")

processed_files = set()

while True:

    files = os.listdir(WATCH_FOLDER)

    for file in files:

        if file.endswith(".csv") and file not in processed_files:

            print(f"📂 New file detected: {file}")

            subprocess.run(["python", "update_database.py"])

            processed_files.add(file)

            print("✅ Vector Database Updated")

    time.sleep(10)   # Check every 10 seconds