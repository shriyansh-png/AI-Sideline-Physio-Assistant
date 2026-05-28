import streamlit as st
from datetime import datetime
from bson import ObjectId

# Import everything from your backend main.py file
import main

st.set_page_config(page_title="Sideline Physio AI Pro", page_icon="🩹", layout="wide")

# Initialize session state variables smoothly
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = None

# ==========================================
# AUTHENTICATION SCREEN INTERFACE
# ==========================================
if not st.session_state.logged_in:
    st.title("🩹 Welcome to Sideline Physio AI")
    
    # BONUS FEATURE: Hidden Diagnostics Connection Health Tool
    with st.expander("🛠️ System Infrastructure Health Check"):
        is_db_up = getattr(main, "db_healthy", False)
        if is_db_up:
            st.success("🟢 Connected to Cloud Infrastructure successfully!")
        else:
            st.error("🔴 Connection issue detected. Please check your network or .env file parameters.")

    tab1, tab2 = st.tabs(["Existing Athlete Login", "Create New Account"])
    
    with tab1:
        login_user = st.text_input("Username", key="l_user")
        login_pass = st.text_input("Password", type="password", key="l_pass")
        if st.button("Log In", use_container_width=True):
            if main.login_user(login_user, login_pass):
                st.session_state.logged_in = True
                st.session_state.username = login_user
                st.rerun()
            else:
                st.error("Incorrect credentials. Please try again.")
                
    with tab2:
        reg_user = st.text_input("Create Username", key="r_user")
        reg_pass = st.text_input("Create Password", type="password", key="r_pass")
        if st.button("Register Account", use_container_width=True):
            if reg_user and reg_pass:
                success, msg = main.register_user(reg_user, reg_pass)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)
            else:
                st.warning("Input fields cannot be blank.")
    st.stop()

# ==========================================
# MAIN CHAT APPLICATION CONSOLE (LOGGED IN)
# ==========================================

with st.sidebar:
    st.title(f"👋 Active Athlete: {st.session_state.username}")
    st.write("---")
    st.subheader("📁 Injury Logs & Timelines")
    
    if st.button("➕ Log New Consultation", use_container_width=True):
        st.session_state.current_chat_id = None
        st.rerun()
        
    try:
        past_chats = list(main.chat_col.find({"username": st.session_state.username}).sort("timestamp", -1))
        for chat in past_chats:
            title = chat.get("summary", "Injury Session")
            if st.button(title, key=str(chat["_id"]), use_container_width=True):
                st.session_state.current_chat_id = chat["_id"]
                st.rerun()
    except Exception:
        st.sidebar.error("Unable to reload past injury archives.")

    st.write("---")
    if st.button("Sign Out of App"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.session_state.current_chat_id = None
        st.rerun()

st.title("🩹 Sideline Physio AI Pro")
st.write("Your premium automated injury response consultant engine.")

active_messages = []
current_body_part = "General"

if st.session_state.current_chat_id:
    current_doc = main.chat_col.find_one({"_id": ObjectId(st.session_state.current_chat_id)})
    if current_doc:
        active_messages = current_doc.get("messages", [])
        current_body_part = current_doc.get("body_part", "General")
        st.info(f"📋 Reviewing Logged Case File: **{current_body_part} Injury**")

# BONUS FEATURE: Interactive Impacted Injury Area Dropdown Tag
if not st.session_state.current_chat_id:
    injury_zone = st.selectbox(
        "🎯 Select Impacted Body Region before prompting:",
        ["Ankle", "Knee", "Hamstring/Thigh", "Shoulder", "Wrist/Hand", "Lower Back", "Head/Neck", "Other Area"]
    )
else:
    st.markdown(f"**Target Area Selected:** `{current_body_part}`")

st.write("---")

# Render active timeline conversations cleanly
for msg in active_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ==========================================
# 🎁 BONUS UTILITIES PANEL (Displays stats and export tools)
# ==========================================
if active_messages:
    st.write("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Current Case Recovery Metrics")
        pain, mobility = main.calculate_recovery_metrics(active_messages)
        st.write(f"Estimated Discomfort/Pain Level: **{pain}%**")
        st.progress(pain / 100)
        st.write(f"Estimated Joint/Muscle Mobility: **{mobility}%**")
        st.progress(mobility / 100)
        
    with col2:
        st.subheader("📋 Export Data for Medical Staff")
        st.write("Share this log with your coach, athletic trainer, or physician.")
        
        # Compile plain text overview
        export_text = f"SIDELINE PHYSIO AI CASE REPORT\nAthlete: {st.session_state.username}\nInjury Zone: {current_body_part}\nDate: {datetime.now().strftime('%Y-%m-%d')}\n\n"
        for m in active_messages:
            role_title = "ATHLETE" if m["role"] == "user" else "R.I.C.E AI"
            export_text += f"[{role_title}]: {m['content']}\n\n"
            
        st.download_button(
            label="📥 Download Full Injury Log",
            data=export_text,
            file_name=f"PhysioAI_{current_body_part}_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

# Process live user messaging 
if prompt := st.chat_input("Log your current symptoms or recovery milestones here..."):
    with st.chat_message("user"):
        st.markdown(prompt)
        
    active_messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("assistant"):
        try:
            ai_response = main.generate_injury_response(active_messages)
            st.markdown(ai_response)
            active_messages.append({"role": "assistant", "content": ai_response})
            
            if st.session_state.current_chat_id is None:
                smart_title = main.generate_chat_summary(prompt, injury_zone)
                
                new_chat_doc = {
                    "username": st.session_state.username,
                    "body_part": injury_zone,
                    "summary": smart_title,
                    "timestamp": datetime.now(),
                    "messages": active_messages
                }
                result = main.chat_col.insert_one(new_chat_doc)
                st.session_state.current_chat_id = result.inserted_id
            else:
                main.chat_col.update_one(
                    {"_id": ObjectId(st.session_state.current_chat_id)},
                    {"$set": {"messages": active_messages, "timestamp": datetime.now()}}
                )
            st.rerun()
            
        except Exception as e:
            st.error(f"Engine Processing Alert: {e}")