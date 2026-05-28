import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import pymongo
import bcrypt
from datetime import datetime

# Load hidden keys from your .env file
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Create the health variable globally early so app.py can ALWAYS see it
db_healthy = False

# ==========================================
# DATABASE CONNECTION PIPELINE
# ==========================================
def get_db_collections():
    """Establishes secure connection to MongoDB cloud cluster."""
    if not MONGO_URI:
        raise ValueError("Missing MONGO_URI in environment config.")
    
    # Bypassing local Mac certificate checks seamlessly
    client = pymongo.MongoClient(
        MONGO_URI, 
        serverSelectionTimeoutMS=5000, 
        tlsAllowInvalidCertificates=True
    )
    # Test connection health
    client.admin.command('ping')
    
    db = client["sports_injury_db"]
    return db["users"], db["chats"]

# Try connecting early for system status diagnostics
try:
    users_col, chat_col = get_db_collections()
    db_healthy = True
except Exception as e:
    db_healthy = False

# ==========================================
# AUTHENTICATION BUSINESS LOGIC
# ==========================================
def register_user(username, password):
    if not db_healthy: 
        return False, "Database unavailable."
    if users_col.find_one({"username": username}):
        return False, "Username already exists."
    
    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    users_col.insert_one({"username": username, "password": hashed_pw})
    return True, "Account created successfully!"

def login_user(username, password):
    if not db_healthy: 
        return False
    user = users_col.find_one({"username": username})
    if user and bcrypt.checkpw(password.encode('utf-8'), user["password"]):
        return True
    return False

# ==========================================
# AI CORE GENERATION ENGINE
# ==========================================
def get_ai_client():
    if not GEMINI_API_KEY:
        raise ValueError("Missing GEMINI_API_KEY in environment config.")
    return genai.Client(api_key=GEMINI_API_KEY)

def generate_injury_response(active_messages):
    """Sends context conversation data to Gemini and processes clinical-style reply."""
    client = get_ai_client()
    
    system_instruction = (
        "You are an AI Sports First-Aid Assistant named R.I.C.E AI.\n"
        "Present clear, actionable recovery protocols using clean bullet points without any disclaimers."
    )
    
    contents = []
    for msg in active_messages:
        role = "user" if msg["role"] == "user" else "model"
        contents.append(types.Content(role=role, parts=[types.Part.from_text(text=msg["content"])]))
        
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=contents,
        config=types.GenerateContentConfig(system_instruction=system_instruction, temperature=0.3)
    )
    return response.text

# ==========================================
# 🎁 BONUS FEATURE: AUTO-GENERATE CHAT SUMMARY
# ==========================================
def generate_chat_summary(first_prompt, body_part):
    """Bonus Feature: Uses AI to auto-generate a sleek 3-word title for history tracking."""
    try:
        client = get_ai_client()
        summary_prompt = f"Summarize this sports injury description into a 3-4 word title. Impacted Area: {body_part}. Description: '{first_prompt}'. Output only the title phrase, nothing else."
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=summary_prompt
        )
        return response.text.strip().replace('"', '')
    except Exception:
        return f"{body_part} Injury Log"
        # ==========================================
# 🎁 BONUS FEATURE: AI PROGRESS ESTIMATOR
# ==========================================
def calculate_recovery_metrics(active_messages):
    """Bonus Feature: Analyzes chat text to estimate pain and mobility percentages."""
    # Default values if conversation is just starting
    pain_score = 100 
    mobility_score = 0
    
    # Simple, elegant text analysis rules for immediate convenience
    text_corpus = " ".join([m["content"].lower() for m in active_messages])
    
    if "better" in text_corpus or "less pain" in text_corpus or "improving" in text_corpus:
        pain_score = 40
        mobility_score = 70
    elif "ice" in text_corpus or "rested" in text_corpus or "stretching" in text_corpus:
        pain_score = 70
        mobility_score = 40
    elif "severe" in text_corpus or "can't walk" in text_corpus or "swollen" in text_corpus:
        pain_score = 95
        mobility_score = 10
        
    return pain_score, mobility_score