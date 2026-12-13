# 🐍 PyBuddy

> A personal terminal chatbot with rule-based responses, persistent memory, and an AI brain.
> Built from scratch as my first Python project — every line learned, typed, and debugged by hand.

---

## ✨ Features

- **Rule-based personality** — greetings, jokes, time/date, small talk (all instant, no API needed)
- **Random responses** — PyBuddy never says the same thing twice
- **Long-term memory** — remembers your name, favorites, and facts across restarts (`memory.json`)
- **AI fallback** — when PyBuddy doesn't know a rule, Google's Gemini answers instead
- **AI + memory fusion** — the AI receives everything PyBuddy knows about you, so answers feel personal
- **Word-aware matching** — understands `"hi"` without false-firing on `"t**hi**s"`

## 🛠️ Built With

- **Python 3** — the language
- **google-genai** — Gemini API for the AI brain
- **PyInstaller** — packaged as a double-clickable `.exe`
- **Git + GitHub** — version control and publishing
- **VS Code** — editor

## 🚀 Getting Started

```powershell
# 1. Clone the repo
git clone https://github.com/neombhele23-blip/PyBuddy.git
cd PyBuddy

# 2. Install the AI library
pip install google-genai

# 3. Set your Gemini API key as an environment variable
setx GEMINI_API_KEY "your-key-here"   # then restart your terminal/VS Code

# 4. Run PyBuddy
python main.py
```

> ⚠️ **Never commit your API key.** It lives in an environment variable, not in the code.

## 💬 Example Conversation

```
========================================
        WELCOME TO PYBUDDY
========================================
You: my name is Neo
PyBuddy: Nice to meet you, Neo!

You: my favorite artist is taylor swift
PyBuddy: Cool! Your favorite artist is taylor swift.

You: what color should i paint my room?
PyBuddy: How about red? I remember it's your favorite! 🎨

You: remember that my cat's birthday is on Saturday
PyBuddy: Got it! I'll remember that.

You: what upcoming milestone do i have planned?
PyBuddy: Your cat's birthday is this Saturday! 🐾🎉
```

## 🧠 How It Works

```
User input
    │
    ▼
Normalize (lowercase, strip, fix "who is" → "what is")
    │
    ▼
Rule engine ──matches?──► Instant local response (greetings, jokes, time, memory commands)
    │ no match
    ▼
Build "fact card" from user_name + memory dictionary
    │
    ▼
Gemini AI (system_instruction = fact card) ──► Personal answer
    │
    ▼
Say "bye" → save memory.json to disk
```

Key ideas: **rules first, AI second** (fast + free for known intents), and **memory as context** (the AI reads PyBuddy's knowledge).

## 📁 Project Structure

```
PyBuddy/
├── main.py        # the entire chatbot
├── .gitignore     # keeps secrets & junk out of Git
└── memory.json    # long-term memory (created at runtime, personal — gitignored)
```

## 🛣️ Development Journey

| Version | Milestone |
|---|---|
| v1.0 | Basic chatbot — functions, loops, conditionals |
| v2.x | Personality — random responses, custom replies, `any()` matching |
| v3.x | Memory — dictionaries, `.split()` parsing, JSON persistence across restarts |
| v4.x | AI brain — Gemini fallback, AI + memory fusion via system instructions |
| v4.5 | Shipping — PyInstaller `.exe`, environment-variable secrets |
| v1.0 🏷️ | **Published to GitHub** |

### 🐛 Legendary Bugs I Debugged

Every one of these taught a lesson:

- The **unsaved file** (white dot) — the disk is the truth, not the editor
- The **misplaced `elif`** — indentation is logic in Python
- `memory = []` vs `memory = {}` — lists and dicts are different tools
- The **stray `?`** — dictionary keys match *exactly*, punctuation included
- The **double space** in output — reading program output as evidence
- Forgetting to say **"bye"** — memory only persists if saving runs
- The **"AQ.Ab" key** — copy buttons vs. tokens vs. actual API keys
- The **empty `.gitignore`** — same unsaved-file bug, two weeks later 😅

## 🔮 Roadmap

- [ ] Conversation history (AI remembers the last few messages)
- [ ] GUI version (buttons and windows)
- [ ] Voice input/output
- [ ] More robust fuzzy matching

## 📚 What I Learned

Python fundamentals (functions, loops, conditionals, lists, dicts, file I/O, JSON), working with APIs and error codes, debugging from output clues, verification habits, packaging executables, Git/GitHub, and keeping secrets out of source code.

---

*Built with junior programming experience, one challenge at a time.* 🐍
