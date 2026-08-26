# Jarvis Voice Assistant — Complete Operating & Termination Guide

This document provides a comprehensive guide on how to run, control, voice-command, build, and **completely terminate/shut down** the **Jarvis Voice Assistant** on Windows.

---

## 1. Global Shortcut Keys (Hotkeys)

These hardware-level hotkeys work globally on Windows at all times (even when Jarvis is minimized or running silently in the background).

| Shortcut Key | Function | Action / Description |
| :--- | :--- | :--- |
| **`Ctrl + Alt + Shift + J`** | **Instant Wake / Speech Trigger** | Stops any ongoing speech immediately and opens the microphone to listen to your voice command. |
| **`Win + Ctrl + J`** | **Toggle Console Window** | Shows or hides the black terminal console window (useful to view live debug logs or hide the UI). |
| **`Ctrl + Alt + Shift + K`** | **Emergency Kill Switch** | **Instantly terminates and shuts down** all Jarvis background processes (`os._exit(0)`). |

---

## 2. Voice Commands & Capabilities Cheat Sheet

Once Jarvis is awakened using `Ctrl + Alt + Shift + J`, speak any of the following commands:

### A. System & Application Controls
- **Open Apps / Websites:** `"Open YouTube"`, `"Open Notepad"`, `"Open Chrome"`, `"Open Spotify"`
- **Volume Management:** `"Volume up"`, `"Volume down"`, `"Mute"`
- **System Diagnostics:** `"What is my battery level?"`, `"What time is it?"`, `"Check bluetooth"`

### B. AI Vision & Memory Recall
- **Screen Analysis (Vision):** `"Look at my screen"`, `"Explain what is on my screen"`, `"Read my screen"`
- **Memory Retrieval (RAG):** `"Do you remember when we talked about..."`, `"Search my memory for..."`
- **Information Search:** `"Search Wikipedia for Quantum Physics"`

### C. Voice Termination / Standby Commands
Speaking any of these phrases puts Jarvis back into silent background standby mode:
- `"Goodbye"`
- `"Sleep"`
- `"Shut down"`
- `"Quit"`
- `"Exit"`
- `"Power down"`
- `"Stop listening"`

---

## 3. Comprehensive Termination Guide (How to Kill / Stop Jarvis)

There are 5 different ways to stop or terminate Jarvis depending on how it is running:

### Method 1: Using the Global Hotkey (Fastest)
- Press **`Ctrl + Alt + Shift + K`** anywhere on Windows.
- *Effect:* Immediately terminates the Python interpreter / `Jarvis.exe` process instantly without waiting.

### Method 2: Voice Command
- Press `Ctrl + Alt + Shift + J` and say: **`"Shut down"`**, **`"Goodbye"`**, or **`"Exit"`**.
- *Effect:* Jarvis speaks a goodbye message ("*Understood, Sir. Returning to standby mode.*") and stops active processing.

### Method 3: Terminal / Command Prompt (`Ctrl + C`)
If running Jarvis via terminal (`python main.py`):
1. Bring the terminal window to focus (or press **`Win + Ctrl + J`** to make it visible).
2. Press **`Ctrl + C`** on your keyboard to interrupt execution.

### Method 4: Task Manager (Windows GUI)
If Jarvis is running silently as an `.exe` or background task:
1. Press **`Ctrl + Shift + Esc`** to open **Windows Task Manager**.
2. Go to the **Details** or **Processes** tab.
3. Locate **`Jarvis.exe`** (or **`python.exe`**).
4. Select it and click **End Task** (or press `Delete`).

### Method 5: Command Line / PowerShell (Force Kill)
To forcefully kill all running instances of Jarvis from PowerShell or Command Prompt:

- **In PowerShell:**
  ```powershell
  Stop-Process -Name "Jarvis" -Force
  Stop-Process -Name "python" -Force
  ```

- **In Command Prompt (CMD):**
  ```cmd
  taskkill /F /IM Jarvis.exe
  taskkill /F /IM python.exe
  ```

---

## 4. How to Run Jarvis

### Method 1: Terminal Mode
```powershell
# 1. Navigate to directory
cd e:\ADHI\PRODUCTIVEE\Projects\Jarvis\Jarvis

# 2. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 3. Run main background process
python main.py

# (Optional) Run text-based chat test mode
python brain.py
```

### Method 2: Executable Software Mode (`.exe`)
- Navigate to `dist/Jarvis.exe` and double-click to launch.
- Ensure `.env` containing `GROQ_API_KEY` is present in the main directory.

---

## 5. Building / Compiling Executable Software

If you edit python code files, rebuild the executable:

- **Standard Silent Build:**
  ```powershell
  pyinstaller Jarvis.spec
  ```
  *(Output executable saved to `dist/Jarvis.exe`)*

- **Debug Build (Terminal Visible):**
  ```powershell
  pyinstaller Jarvis_Debug.spec
  ```
  *(Output executable saved to `dist/Jarvis_Debug.exe`)*

---

## 6. Running at Windows Startup

To launch Jarvis automatically when Windows boots:
1. Press `Win + R`, type `shell:startup`, press Enter.
2. Paste a shortcut to `e:\ADHI\PRODUCTIVEE\Projects\Jarvis\Jarvis\dist\Jarvis.exe`.

---

## 7. Troubleshooting & FAQ

- **Issue: Hotkeys do not respond.**
  - *Solution:* Run PowerShell or `Jarvis.exe` **as Administrator**.
- **Issue: `Error code: 404 - The model 'llama-3.1-8b-instant' does not exist`**
  - *Solution:* Fixed in `brain.py` by updating `GROQ_MODEL` to active model `groq/compound-mini`.
- **Issue: Jarvis cannot find API key.**
  - *Solution:* Ensure `.env` file exists with `GROQ_API_KEY=gsk_...`.
