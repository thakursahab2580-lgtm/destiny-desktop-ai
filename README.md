# Destiny AI — Offline Desktop Assistant

Built with a focus on system design, real-time processing, and clean UI architecture.
A premium offline AI desktop assistant with real-time voice interaction and a cinematic PyQt6 interface.

---

## 🧠 Overview

Destiny is a system-level AI assistant designed to run entirely offline.
It combines speech recognition, wake-word detection, and a dynamic visual interface into a seamless real-time experience.

Unlike traditional assistants, Destiny focuses on:

* Minimalism
* Stability
* Real-time responsiveness
* Clean system architecture

---

## 🚀 Features

* 🎙 Wake word detection ("Destiny") using Porcupine
* 🧠 Offline speech recognition using Vosk
* 🎨 Cinematic ring-based UI built with PyQt6
* 📊 Real-time mic visualization (RMS + FFT)
* 🔄 State-driven system (Idle / Listening / Thinking / Speaking)
* ⚡ Event-driven backend architecture

---

## 🖼 Preview

![Destiny UI](assets/destiny-ui.png)

---

## ⚙️ Architecture

```text
Wake Word → STT → Assistant → Executor → TTS
                 ↓
            State Manager → GUI
```

---

## 🧰 Tech Stack

* Python 3.10
* PyQt6 (GUI Rendering)
* Vosk (Offline Speech-to-Text)
* Porcupine (Wake Word Detection)
* PyAudio (Microphone Input)

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## 🔑 Setup

1. Create `.env` file:

```bash
cp .env.example .env
```

2. Add your Porcupine key:

```
PORCUPINE_ACCESS_KEY=your_key_here
```

3. Download a Vosk model and place it in the project directory.

---

## ▶️ Run

```bash
python main.py
```

---

## 🎯 Vision

Destiny is being built as a **premium desktop AI system**, not just a voice assistant.

Future direction includes:

* Expanded command system
* Context awareness
* Frontend interaction panel
* System-level integrations

---

## 📌 Status

Active development 🚧
