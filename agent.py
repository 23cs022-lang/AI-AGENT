import streamlit as st
import wikipedia
import boto3
from datetime import datetime
import time
import pandas as pd

# Page config
st.set_page_config(page_title="AI Research Agent", page_icon="🤖", layout="centered")

# Custom CSS
st.markdown("""
<style>
.report-box {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #444;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1 style='text-align:center;'>🤖 Autonomous Research Agent</h1>", unsafe_allow_html=True)
st.write("### Generate research reports with AI + Cloud + Visualization 📊")

# Input
topic = st.text_input("📌 Enter your topic:", placeholder="e.g. AI in Healthcare")

# Button
if st.button("🚀 Generate Report"):

    if topic.strip() == "":
        st.warning("⚠️ Please enter a topic")
    else:
        progress = st.progress(0)

        st.write("🤖 Initializing Agent...")
        time.sleep(0.5)
        progress.progress(20)

        st.write("🧠 Understanding topic...")
        time.sleep(0.5)
        progress.progress(40)

        st.write("🔍 Generating sub-questions...")
        time.sleep(0.5)
        progress.progress(60)

        questions = [
            topic,
            topic + " applications",
            topic + " advantages and disadvantages"
        ]

        st.subheader("📌 Sub-Questions")
        for i, q in enumerate(questions, 1):
            st.write(f"**{i}. {q}**")

        # Fetch data
        def get_data(q):
            try:
                return wikipedia.summary(q, sentences=3)
            except:
                try:
                    return wikipedia.summary(topic, sentences=3)
                except:
                    return "No data found."

        answers = [get_data(q) for q in questions]

        progress.progress(80)

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Report
        report = f"""
📚 Topic: {topic}  
🕒 Generated on: {current_time}

---

### 1. Introduction
{answers[0]}

---

### 2. Applications
{answers[1]}

---

### 3. Advantages & Challenges
{answers[2]}

---

### ✅ Conclusion
This report shows how {topic} is transforming industries with efficiency and automation.
"""

        progress.progress(100)

        # Show report
        st.subheader("📄 Final Report")
        st.markdown(f'<div class="report-box">{report}</div>', unsafe_allow_html=True)

        # 📊 CHART SECTION (NEW 🔥)
        st.subheader("📊 Content Distribution Analysis")

        data = {
            "Section": ["Introduction", "Applications", "Challenges"],
            "Content Size": [
                len(answers[0]),
                len(answers[1]),
                len(answers[2])
            ]
        }

        df = pd.DataFrame(data)

        st.bar_chart(df.set_index("Section"))

        # Save locally
        file_name = topic.replace(" ", "_") + "_report.txt"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(report)

        st.success(f"✅ Saved locally as {file_name}")

        # Download
        st.download_button(
            label="📥 Download Report",
            data=report,
            file_name=file_name,
            mime="text/plain"
        )

        # Upload to AWS
        st.write("☁️ Uploading to AWS S3...")
        time.sleep(1)

        try:
            s3 = boto3.client('s3')
            s3.put_object(
                Bucket="ai-agent-99",
                Key=file_name,
                Body=report
            )
            st.success("☁️ Uploaded to AWS S3 successfully!")
        except Exception as e:
            st.error(f"❌ AWS Error: {e}")