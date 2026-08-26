# Jarvis Voice Assistant — Complete Operating & Working Guide

> My local AI assistant that runs on Windows. Powered by Groq LLM to open apps, check battery, analyze screen vision, recall memories, talk back, and operate system-level tasks.

---

## Quick Q&A Overview (README Summary)

- **What is it?** — A voice-activated Windows assistant using Groq LLM.
- **How do I install it?** — Activate virtual environment (`.\venv\Scripts\Activate.ps1`) and run `pip install -r requirements.txt`.
- **How do I run it?** — Press **`Ctrl+Alt+Shift+J`** global hotkey to wake up Jarvis and start speaking.
- **How do I stop it?** — Press **`Ctrl+Alt+Shift+K`** global hotkey for Emergency Shutdown / Standby Mode.
- **How do I see the Dashboard / Logs?** — Press **`Win+Ctrl+J`** to toggle the terminal console window.

---

## 1. Global Shortcut Keys (Hotkeys)

These hardware-level hotkeys work system-wide on Windows even when Jarvis is minimized or running silently in the background:

| Shortcut Key | Function | Action / Description |
| :--- | :--- | :--- |
| **`Ctrl + Alt + Shift + J`** | **Instant Wake / Speech Trigger** | Stops any ongoing speech immediately and opens the microphone to listen to your voice command. |
| **`Win + Ctrl + J`** | **Toggle Console Window / Dashboard** | Shows or hides the black terminal console window to monitor live system logs. |
| **`Ctrl + Alt + Shift + K`** | **Emergency Kill Switch / Shutdown** | **Instantly terminates and shuts down** all Jarvis background processes (`os._exit(0)`). |

---

## 2. How to Run Jarvis

### Method 1: Running in Terminal (Development Mode)
```powershell
# 1. Navigate to the project directory
cd e:\ADHI\PRODUCTIVEE\Projects\Jarvis\Jarvis

# 2. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 3. Start main background voice service
python main.py

# (Optional) Run text-based chat test mode (no microphone needed)
python brain.py
```

### Method 2: Running as Standalone Executable (`dist/Jarvis.exe`)
1. Navigate to `dist/Jarvis.exe` in File Explorer.
2. Ensure `.env` file containing `GROQ_API_KEY=gsk_...` is in the project folder.
3. Double-click **`Jarvis.exe`** (or launch via `dist/Jarvis - Shortcut.lnk`).
4. Jarvis automatically hides its console window and sits silently in the background.

---

## 3. How to Build / Rebuild the Executable (`.exe`)

If you modify code in `main.py`, `brain.py`, `actions.py`, etc., recompile using PyInstaller:

- **Standard Silent Build:**
  ```powershell
  pyinstaller Jarvis.spec
  ```
  *(Output compiled executable is saved to `dist/Jarvis.exe`)*

- **Debug Build (Console Window Always Visible):**
  ```powershell
  pyinstaller Jarvis_Debug.spec
  ```
  *(Output compiled executable is saved to `dist/Jarvis_Debug.exe`)*

---

## 4. Full Termination Guide (5 Ways to Stop / Kill Jarvis)

### Method 1: Global Hotkey (Fastest)
- Press **`Ctrl + Alt + Shift + K`** anywhere on Windows to terminate the process instantly.

### Method 2: Voice Command
- Wake Jarvis (`Ctrl + Alt + Shift + J`) and say: **`"Shut down"`**, **`"Goodbye"`**, **`"Exit"`**, or **`"Sleep"`**.

### Method 3: Terminal Shortcut (`Ctrl + C`)
- Focus the terminal window (or press `Win + Ctrl + J` to unhide it) and press **`Ctrl + C`**.

### Method 4: Windows Task Manager
- Press **`Ctrl + Shift + Esc`**, locate **`Jarvis.exe`** or **`python.exe`**, right-click and click **End Task**.

### Method 5: Command Line / PowerShell Force Kill
- **PowerShell:** `Stop-Process -Name "Jarvis" -Force; Stop-Process -Name "python" -Force`
- **Command Prompt (CMD):** `taskkill /F /IM Jarvis.exe /IM python.exe`

---

## 5. Voice Commands Reference

Once awakened with `Ctrl + Alt + Shift + J`:

- **Apps & Web:** `"Open YouTube"`, `"Open Notepad"`, `"Open Chrome"`, `"Open Spotify"`
- **System Info & Volume:** `"Volume up"`, `"Volume down"`, `"Mute"`, `"What is my battery level?"`, `"What time is it?"`
- **Vision & Memory:** `"Look at my screen"`, `"Explain what is on my screen"`, `"Do you remember when we talked about..."`
- **Search:** `"Search Wikipedia for Artificial Intelligence"`

---

## 6. Auto-Start at Windows Startup

1. Press `Win + R`, type `shell:startup`, hit Enter.
2. Create a shortcut pointing to `dist/Jarvis.exe`.
