# 🌌 AETHER - Space CLI

A clean terminal-based space dashboard that displays real-time data about the ISS, astronauts in space, and NASA's Astronomy Picture of the Day (APOD).

Built using Python + Rich CLI for a modern terminal UI experience.

---
## 🌌 Overview

AETHER is a Python-based terminal dashboard that displays real-time space data using public APIs. It shows the ISS location, astronauts in space, and NASA’s Astronomy Picture of the Day (APOD) in a clean, structured CLI interface built with Rich.

The project is designed to demonstrate API integration, clean architecture, and terminal UI design in Python.

---
## 🚀 Features

- 🛰 Live ISS location tracker
- 👨‍🚀 Current astronauts in space
- 🌌 NASA APOD (Astronomy Picture of the Day)
- 🚀 Space events (static dataset)
- 📊 Clean terminal dashboard UI using Rich
- 🌐 API integration with real-time space data

---
## Parts made with ai
- ui 
- fallback systems improvements
- debugging
- fixing mistakes
---

## 🧠 APIs Used

- ISS Location  
  `http://api.open-notify.org/iss-now.json`

- Astronaut Data  
  `http://api.open-notify.org/astros.json`

- ISS Pass Prediction  
  `http://api.open-notify.org/iss-pass.json`

- NASA APOD  
  `https://api.nasa.gov/planetary/apod`

---

## 📦 Installation

```bash
git clone https://github.com/your-username/aether.git
cd aether
pip install -r requirements.txt
```
---

## ▶️ Usage

- Run full dashboard

```bash
python main.py
```
---

## 🖥 Example Output
```
╭────────────────────────────────────────────────────────╮
│                                                        │
│       █████╗ ███████╗████████╗██╗  ██╗███████╗██████╗  │
│      ██╔══██╗██╔════╝╚══██╔══╝██║  ██║██╔════╝██╔══██╗ │
│      ███████║█████╗     ██║   ███████║█████╗  ██████╔╝ │
│      ██╔══██║██╔══╝     ██║   ██╔══██║██╔══╝  ██╔══██╗ │
│      ██║  ██║███████╗   ██║   ██║  ██║███████╗██║  ██║ │
│      ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ │
│                                                        │
╰────────────────────────────────────────────────────────╯
AETHER  space cli

AETHER CONTROL CENTER

┌──── ISS ────┐   ┌──── ASTRONAUTS ────┐
│ Lat: ...    │   │ Total: 12          │
│ Lon: ...    │   │ - Oleg Kononenko   │
└─────────────┘   └────────────────────┘
┌────EVENTS────┐
|   ........   |
└──────────────┘
┌────APOD──────┐
|   ........   |
└──────────────┘
```
---

## 🏗 Project Structure
```
Aether/
│
├── main.py        # CLI entry point
├── api.py         # API handlers
├── ui.py          # Terminal UI (Rich)
├── utils.py       # Helpers (time, location, etc.)
└── README.md
```
---

## ⚙️ Requirements
- Python 3.8+

- requests

- rich

Install dependencies:
```
pip install requests rich
pip install -r requirements.txt
```
---
## 📡 Notes
>Uses public APIs (may occasionally fail due to rate limits)
>
>Designed for educational + demo purposes
>
>No API key required except optional NASA DEMO_KEY
>
>This project is for educational and learning purposes
---
## 🧠 Future Ideas
- Live auto-refresh dashboard
- ISS path animation
- Better error logging system
- Config file support
- CLI flags (--live, --json, --compact)

## 👨‍💻 Author

_@InsightNav_

Built as a learning project for exploring:

- API integration
- Terminal UI design
- Python project structuring

---

## 📜 License

MIT

---
## ⭐ If you like it

>Star the repo , contribute to it and explore space from your terminal 🚀