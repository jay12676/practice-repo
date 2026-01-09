import streamlit as st
from utils.stt import record_and_transcribe
from gemini import generate_questions
from utils.report_pdf import generate_pdf

st.set_page_config(page_title="AI Interviewer", layout="centered")

# ------------------ INIT ------------------
if "stage" not in st.session_state:
    st.session_state.stage = "topic"

st.title("AI Interview System")

# ------------------ TOPIC PAGE ------------------
if st.session_state.stage == "topic":
    st.subheader("Select Interview Topic")

    topic = st.text_input("Enter interview topic / role")

    if st.button("Start Interview"):
        if topic.strip():
            st.session_state.topic = topic

            with st.spinner("Generating interview questions..."):
                try:
                    st.session_state.questions = generate_questions(topic, n=5)
                except Exception:
                    st.warning("Could not fetch questions from API. Using default questions.")
                    st.session_state.questions = [
                        "Tell me about yourself",
                        "Why are you interested in this topic?",
                        "What are your strengths?",
                        "Describe a challenge you overcame",
                        "Where do you see yourself in 5 years?"
                ]


            st.session_state.current_q = 0
            st.session_state.answers = []
            st.session_state.voice_answer = ""
            st.session_state.stage = "interview"

            st.rerun()
        else:
            st.warning("Please enter a topic")

# ------------------ INTERVIEW PAGE ------------------
elif st.session_state.stage == "interview":

    q_index = st.session_state.current_q
    question = st.session_state.questions[q_index]

    st.subheader("Interviewer")
    st.write(question)

    st.subheader("Your Answer")
    col1, col2 = st.columns([1, 3])

    # RECORD BUTTON
    with col1:
        record_clicked = st.button("Record")

    if record_clicked:
        with st.spinner("Recording... Speak clearly for 10 seconds"):
            text = record_and_transcribe()

            if text.strip() == "":
                st.session_state.voice_answer = ""
                st.warning("No clear audio detected. Please speak louder or type your answer.")
            else:
                st.session_state.voice_answer = text
                st.success("Recording complete. Text filled below.")

        # Force text area update
        st.session_state[f"answer_{q_index}"] = st.session_state.voice_answer

    # TEXT AREA (state-driven)
    answer = st.text_area(
        "Speak or type your answer",
        key=f"answer_{q_index}"
    )

    # SUBMIT BUTTON
    if st.button("Submit Answer"):
        if answer.strip() == "":
            st.warning("Please record or type an answer before submitting.")
        else:
            st.session_state.answers.append(answer)
            st.session_state.current_q += 1
            st.session_state.voice_answer = ""

            if st.session_state.current_q >= len(st.session_state.questions):
                st.session_state.stage = "report"

            st.rerun()

# ------------------ REPORT PAGE ------------------
elif st.session_state.stage == "report":
    st.subheader("Interview Report")

    st.write("Topic:", st.session_state.topic)

    for i, ans in enumerate(st.session_state.answers):
        st.write(f"Q{i+1}: {st.session_state.questions[i]}")
        st.write(f"A: {ans}")

    pdf_path = "interview_report.pdf"

    generate_pdf(
        st.session_state.topic,
        st.session_state.questions,
        st.session_state.answers,
        pdf_path
    )

    with open(pdf_path, "rb") as f:
        st.download_button(
            label="Download Report as PDF",
            data=f,
            file_name="Interview_Report.pdf",
            mime="application/pdf"
        )
