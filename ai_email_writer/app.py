import streamlit as st
from ai_engine import generate_email
from email_sender import send_email
from storage import load_data, save_data

st.set_page_config(page_title="AI Email Writer", layout="centered")

st.title("AI Email Writer")
st.caption("Free • Offline • No Paid APIs")

st.info(
    "📧 Email sending is configured during deployment using secure credentials.\n"
    "No passwords are collected in the interface."
)

# -------- Session State --------
for k in ["instruction", "recipient", "email", "tone"]:
    if k not in st.session_state:
        st.session_state[k] = ""

# -------- Presets --------
st.subheader("Email Type Presets")

c1, c2, c3, c4, c5 = st.columns(5)

if c1.button("Leave Request"):
    st.session_state.instruction = "Write a professional leave request email."

if c2.button("Project Update"):
    st.session_state.instruction = "Write a professional project update email."

if c3.button("Client Follow-up"):
    st.session_state.instruction = "Write a polite client follow-up email."

if c4.button("Cold Email"):
    st.session_state.instruction = "Write a professional cold outreach email."

if c5.button("Apology Email"):
    st.session_state.instruction = "Write a sincere apology email."

st.divider()

# -------- Inputs --------
st.session_state.instruction = st.text_area(
    "Email instruction",
    value=st.session_state.instruction
)

st.session_state.tone = st.selectbox(
    "Select email tone",
    ["Professional", "Friendly", "Formal", "Apology", "Follow-up"]
)

st.session_state.recipient = st.text_input(
    "Recipient email",
    value=st.session_state.recipient
)

# -------- Generate --------
if st.button("Generate Email"):
    if not st.session_state.instruction.strip():
        st.warning("Please enter email instructions.")
    else:
        st.session_state.email = generate_email(
            st.session_state.instruction,
            st.session_state.tone
        )

# -------- Display --------
if st.session_state.email:
    edited = st.text_area(
        "Generated Email",
        st.session_state.email,
        height=280
    )

    col1, col2 = st.columns(2)

    # Save Draft
    with col1:
        if st.button("Save Draft"):
            data = load_data()
            data["drafts"].append(edited)
            save_data(data)
            st.success("Draft saved")

    # Send Email
    with col2:
        if st.button("Send Email"):
            if not st.session_state.recipient.strip():
                st.error("Recipient email is required.")
            elif not edited.strip():
                st.error("Email content is empty.")
            else:
                try:
                    lines = edited.splitlines()
                    subject = "AI Email"
                    body = edited

                    if lines and lines[0].lower().startswith("subject:"):
                        subject = lines[0][8:].strip()
                        body = "\n".join(lines[1:]).strip()

                    send_email(
                        to_email=st.session_state.recipient,
                        subject=subject,
                        body=body
                    )

                    data = load_data()
                    data["sent"].append(edited)
                    save_data(data)

                    st.success("Email sent successfully")
                    st.session_state.email = ""

                except Exception as e:
                    st.error(f"Failed to send email: {e}")
