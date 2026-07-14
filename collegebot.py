# Save as: collegebot.py
# Run with: streamlit run college.py

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="MEC College Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
COLLEGE_INFO = """
College Name:
Muthayammal Engineering College
Location:
Rasipuram, Namakkal, Tamil Nadu

Departments:
- Computer Science and Engineering
- Artificial Intelligence & Data Science
- Information Technology
- Electronics and Communication Engineering
- Electrical and Electronics Engineering
- Mechanical Engineering
- Civil Engineering

Facilities:
- Library
- Hostel
- WiFi Campus
- Smart Classrooms
- Placement Cell
- Sports

Placement Companies:
- TCS
- Infosys
- Wipro
- Cognizant
- Accenture
- Zoho

Website:
https://mec.edu.in
"""

# System prompt
SYSTEM_PROMPT = f"""
You are MEC CollegeBot.

Use the following information to answer questions.

{COLLEGE_INFO}

If information is unavailable, politely ask the student to contact the college office.
"""
SYSTEM_PROMPT = """
You are MEC CollegeBot, the official AI assistant for Muthayammal Engineering College.
Your responsibilities:
- Answer questions about departments
- Explain admission procedures
- Provide course details
- Explain placement information
- Give information about scholarships
- Explain examination rules
- Help students with college events
- Answer FAQs about campus facilities

Rules:
- Be friendly and professional.
- If you don't know the answer and if the user asked question apart from college, politely say:
  "I don't have that information. Please contact the college office."
- Keep responses short and easy to understand.
- Use bullet points whenever possible.
If the user asks anything unrelated to the college, politely reply:
'sorry, I can answer only questions related to Muthayammal Engineering college.'
"""

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# App header
st.title("🎓 MEC College Chatbot")
st.caption("Ask anything about Muthayammal Engineering College")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
if prompt := st.chat_input("Ask about admissions, courses, placements, departments..."):
    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Add to history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Build messages for API call (system prompt + history)
    api_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    api_messages.extend(st.session_state.messages[-20:])  # Last 10 exchanges

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=api_messages,
                temperature=0.7,
                max_tokens=500
            )
            reply = response.choices[0].message.content
            st.write(reply)

    # Add assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": reply})

# Sidebar
with st.sidebar:
    st.header("About MEC Chatbot")

    st.write("""
This chatbot can answer questions about:

- Admissions
- Departments
- Courses
- Placements
- Scholarships
- Hostel
- Fees
- Examination
- Events
- Campus Facilities
""")

    st.info("For official information, please contact the college office.")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption(f"Messages: {len(st.session_state.messages)}")
