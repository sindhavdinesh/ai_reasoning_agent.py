import streamlit as st

st.set_page_config(page_title="AI Reasoning Agent", layout="centered")

st.title("🧠 AI Reasoning Agent")

question = st.text_area(
    "Enter a logical question",
    placeholder="Example: If a train travels 60 km in 1 hour, how far will it go in 3 hours?"
)

if st.button("Think & Answer"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        st.subheader("🧩 Reasoning Steps")

        # Simple demo reasoning
        st.write("1️⃣ Understand the question")
        st.write("2️⃣ Identify given data")
        st.write("3️⃣ Apply logic step-by-step")
        st.write("4️⃣ Reach the conclusion")

        st.subheader("✅ Final Answer")
        st.success(
            "This is a demo reasoning output. "
            "The agent shows step-by-step thinking before answering."
        )
