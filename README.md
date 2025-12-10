# Assistant

# 🧠 **Onix Voice Assistant (Python Project)**

A lightweight voice-controlled personal assistant built using Python.
Onix can listen, speak, answer questions, open apps/websites, tell time, and fetch quick Wikipedia results.

---

## ⭐ **Features**

* 🎤 **Voice Recognition** using Google Speech API
* 🔊 **Text-to-Speech** (pyttsx3, offline)
* 🌐 **Open Websites** (YouTube, Google, Instagram)
* 🎶 **Play Music** through Spotify links
* 🕒 **Tells Current Time**
* 📘 **Fast Wikipedia Search** (2-line summary)
* 👋 **Smart Greeting** based on time
* 🛑 **Exit anytime** by saying “exit”, “quit”, or “stop”

---

## 🛠 **Technologies Used**

| Library              | Use                    |
| -------------------- | ---------------------- |
| `speech_recognition` | Converts voice → text  |
| `pyttsx3`            | Converts text → speech |
| `wikipedia`          | Fetches information    |
| `webbrowser`         | Opens URLs             |
| `datetime`           | Time & greeting        |
| `time`               | Delay handling         |

---

## 📂 **Project Structure**

```
OnixAssistant/
├── onix.py
├── README.md
└── requirements.txt
```

---

## 📦 **Installation**

### 1️⃣ Install dependencies


pip install pyttsx3 SpeechRecognition wikipedia
```

### 2️⃣ Install microphone driver (if needed)


pip install pipwin
pipwin install pyaudio
```

### 3️⃣ Run the assistant


python onix.py
```

---

## ⚙️ **How It Works**

### **1. Greeting System**

Onix detects the current hour and greets you:

* Good morning
* Good afternoon
* Good evening
* Hello (for late night)

---

### **2. Listening Mode**

Uses your microphone to listen and convert your speech to text.

---

### **3. Command Processing**

Onix identifies keywords and performs actions:

| Command                           | Result                |
| --------------------------------- | --------------------- |
| “open youtube”                    | Opens YouTube         |
| “open google”                     | Opens Google          |
| “open instagram”                  | Opens Instagram       |
| “play finding her”                | Opens song on Spotify |
| “play aarti”                      | Opens devotional song |
| “show time”                       | Speaks time           |
| “what is X / who is X / search X” | Wikipedia summary     |
| “exit / stop / quit”              | Closes assistant      |

---

## 🧪 **Example Commands**

* *“Open YouTube”*
* *“Who is Elon Musk?”*
* *“What is Artificial Intelligence?”*
* *“Play aarti”*
* *“Show time”*
* *“Exit”*

---

## 🛑 **Stopping the Assistant**

Say:

```
exit
```

or

```
stop
```

---

## 📄 **License**

Free to use for personal and educational projects.

---

## 👤 **Author**

**Devashish Ghosh**

