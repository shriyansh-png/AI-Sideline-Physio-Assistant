# 🩹 Sideline Physio AI Pro

An AI-powered sports injury assistant designed to help athletes receive immediate first-aid guidance, track recovery progress, and maintain organized injury consultation logs.

Built using **Python**, **Streamlit**, **MongoDB**, and **Google Gemini AI**.

---

# 🚀 Features

## 🔐 Secure Athlete Authentication

* User registration and login system
* Password hashing using `bcrypt`
* MongoDB-based account storage

---

## 🤖 AI Sports Injury Assistant

* AI-generated first-aid and recovery guidance
* Uses Google Gemini 2.5 Flash model
* Clinical-style responses optimized for sports injuries

---

## 📁 Injury Consultation Logs

* Stores previous injury conversations
* Automatic injury session history tracking
* Sidebar navigation for reopening past consultations

---

## 🧠 Smart AI Chat Summaries

Automatically generates short consultation titles for easy organization.

Example:

* “Mild Ankle Sprain”
* “Shoulder Impact Recovery”

---

## 📊 Recovery Metrics Estimation

Basic AI-assisted analysis of:

* Estimated pain/discomfort level
* Estimated mobility percentage

Generated dynamically from conversation context.

---

## 📥 Medical Report Export

Download complete injury consultation logs as `.txt` reports for:

* Coaches
* Physiotherapists
* Athletic trainers
* Doctors

---

## 🛠️ Infrastructure Health Check

Built-in diagnostics panel to verify:

* MongoDB cloud connectivity
* Environment configuration status

---

# 🧰 Tech Stack

| Technology       | Purpose                         |
| ---------------- | ------------------------------- |
| Python           | Core backend logic              |
| Streamlit        | Frontend web interface          |
| MongoDB Atlas    | Cloud database                  |
| Google Gemini AI | AI response generation          |
| bcrypt           | Password hashing                |
| dotenv           | Environment variable management |

---

# 📂 Project Structure

```bash
├── app.py          # Streamlit frontend application
├── main.py         # Backend logic + AI engine
├── .env            # Hidden API keys and environment variables
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/sideline-physio-ai.git
cd sideline-physio-ai
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Configure Environment Variables

Create a `.env` file:

```env
MONGO_URI=your_mongodb_connection_string
GEMINI_API_KEY=your_gemini_api_key
```

---

## 4️⃣ Run the Application

```bash
streamlit run app.py
```

---

# 🧪 Example Use Cases

* Sideline sports injury assessment
* Athlete recovery monitoring
* First-aid consultation assistant
* Training staff support tool
* Physiotherapy log management

---

# 📸 Core Modules

## `main.py`

Handles:

* Database connection
* Authentication logic
* AI generation engine
* Recovery metric analysis
* Chat summary generation

---

## `app.py`

Handles:

* Streamlit UI
* Session state management
* Chat rendering
* Injury logs
* Export utilities

---

# 🔒 Security Notes

* Passwords are securely hashed using `bcrypt`
* Sensitive credentials stored using `.env`
* MongoDB cloud connection protected through environment variables

---

# 🌟 Future Improvements

* Voice-based injury logging
* AI image analysis for injuries
* Real-time physiotherapy recommendations
* Injury severity prediction
* Multi-language support
* PDF medical report export

---

# 👨‍💻 Author

Developed by **Shriyansh Tripathy**

---

# 📜 License

This project is open-source and available under the MIT License.
