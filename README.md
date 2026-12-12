# 🤖 My First AI Agent

In this project you will build your own AI helper (called an **agent**) that runs **on your own computer**. You don't need the internet once it's set up.

We use three tools:

| Tool | What it does |
|------|--------------|
| **Ollama** | Runs the AI "brain" (the model) on your computer |
| **qwen3:1.7b** | The AI model, the brain itself (about 1.4 GB) |
| **Strands Agents** | A Python library that turns the model into an agent that can use tools, like a calculator |

> 💡 **How to read this guide**
> - Some steps say **🍎 Mac** or **🪟 Windows**. Only do the one for your computer.
> - Grey boxes like `this` are commands. Type them (or copy and paste) into the **Terminal**, then press **Enter**.
> - Tick each box ✅ as you finish a step.

---

## Step 0: Open a Terminal

The Terminal is a window where you type commands for the computer.

**🍎 Mac:** Press `Cmd` + `Space`, type **Terminal**, press **Enter**.

**🪟 Windows:** Click Start, type **PowerShell**, press **Enter**.

**Using VS Code?** You can use its built-in terminal instead: open this project folder in VS Code, then click **Terminal → New Terminal** at the top.

- [ ] I have a Terminal open

---

## Step 1: Install Ollama

1. Go to **https://ollama.com/download**
2. Pick **macOS** or **Windows** and download it.
3. Install it:
   - **🍎 Mac:** Open the downloaded file, drag **Ollama** into **Applications**, then open Ollama from Applications. A little llama icon 🦙 appears in the menu bar at the top of the screen.
   - **🪟 Windows:** Double-click `OllamaSetup.exe` and click **Install**. When it finishes, a llama icon 🦙 appears in the system tray (bottom-right, near the clock; you may need to click the **^** arrow to see it).

### Check that Ollama is running

Open your web browser and go to: **http://localhost:11434**

You should see the words: **`Ollama is running`** 🎉

Or check from the Terminal instead:

**🍎 Mac:**
```
curl http://localhost:11434
```

**🪟 Windows:**
```
curl.exe http://localhost:11434
```

- [ ] I can see "Ollama is running"

---

## Step 2: Download the AI model

This downloads the AI brain. It is about **1.4 GB**, so use good Wi-Fi and be patient ☕.

```
ollama pull qwen3:1.7b
```

When it's done, check it is there:

```
ollama list
```

You should see `qwen3:1.7b` in the list.

> ❗ If it says `ollama: command not found` (Mac) or `ollama is not recognized` (Windows): close the Terminal, open a new one, and try again.

- [ ] I can see `qwen3:1.7b` in the list

---

## Step 3: Install Python

You need **Python 3.10 or newer** (3.12 is best).

### First, check if you already have it

**🍎 Mac:**
```
python3 --version
```

**🪟 Windows:**
```
py --version
```

If it shows `Python 3.10` or a higher number (like `Python 3.12.4`), skip to **Step 4**. 👍

### If you don't have it (or the number is too low)

1. Go to **https://www.python.org/downloads/**
2. Download **Python 3.12** and run the installer.
   - **🪟 Windows:** ⚠️ On the very first screen, **tick the box "Add python.exe to PATH"** before clicking **Install Now**. This is important!
3. Close the Terminal, open a new one, and run the version check again.

- [ ] Python version is 3.10 or higher

---

## Step 4: Go to the project folder

Your Terminal needs to be "inside" this project folder.

> **Using VS Code's terminal?** It's already in the right place. Skip to Step 5.

Type `cd ` (with a space after it), then **drag this project folder** from Finder / File Explorer into the Terminal window. The folder's path appears. Press **Enter**.

It will look something like this:

**🍎 Mac:**
```
cd /Users/yourname/Documents/StrandsAgent_VSC
```

**🪟 Windows:**
```
cd C:\Users\yourname\Documents\StrandsAgent_VSC
```

- [ ] My Terminal is in the project folder

---

## Step 5: Make a virtual environment

A **virtual environment** (called `venv`) is like a private toolbox just for this project, so the things you install don't mix with the rest of your computer.

### Create it (only once)

**🍎 Mac:**
```
python3.12 -m venv venv
```
(If that says "command not found", try `python3 -m venv venv` instead.)

**🪟 Windows:**
```
py -3.12 -m venv venv
```
(If that doesn't work, try `py -m venv venv` instead.)

A new folder called `venv` appears in the project.

### Turn it on (every time you open a new Terminal)

**🍎 Mac:**
```
source venv/bin/activate
```

**🪟 Windows (PowerShell):**
```
.\venv\Scripts\Activate.ps1
```

✅ It worked if you see **`(venv)`** at the start of the line in your Terminal.

> ❗ **Windows: red error saying "running scripts is disabled on this system"?**
> Run this once, type **Y** if it asks, then try the activate command again:
> ```
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

- [ ] I can see `(venv)` in my Terminal

---

## Step 6: Install Strands Agents

Make sure you can see `(venv)`, then type (same on Mac and Windows):

```
pip install "strands-agents[ollama]"
```

Lots of text will scroll by. Wait until it finishes and you get your prompt back.

- [ ] Strands Agents is installed

---

## Step 7: Run your first agent! 🚀

Make sure Ollama is running (Step 1) and you can see `(venv)` (Step 5).

```
python HelloAgent.py
```

The agent will think for a moment and then answer: *"What is the capital of Canada?"* 🇨🇦

Now try the agent that can use a **calculator tool**:

```
python Calculator.py
```

### Have fun with it

- Open `HelloAgent.py` and change the question on the last line. Ask it anything!
- Open `Calculator.py` and change `"what is 2+2 ?"` to a harder sum, like `"what is 12 to the power of 3?"`.

- [ ] My agent answered me!

---

## 🏆 Challenge: Build the calculator yourself

Open `Calculator_temp.py`. It has the instructions but **no code** for the calculator. Your job is to write the `calculator` function yourself, so the agent can use it.

Stuck? Peek at `Calculator.py` for help, but try on your own first!

---

## 📁 What's in this folder

| File | What it is |
|------|------------|
| `HelloAgent.py` | The simplest agent: asks one question |
| `Calculator.py` | An agent that can use a calculator tool |
| `Calculator_temp.py` | Challenge: write the calculator tool yourself |
| `venv/` | Your private Python toolbox (made in Step 5) |

---

## 🔁 Next time you want to play

You don't need to install everything again. Just:

1. Start **Ollama** (open the app; check for the 🦙 icon).
2. Open a Terminal and go to the project folder (Step 4).
3. Turn on the venv:
   - 🍎 Mac: `source venv/bin/activate`
   - 🪟 Windows: `.\venv\Scripts\Activate.ps1`
4. Run your agent: `python HelloAgent.py`

---

## 🛑 How to stop Ollama

Ollama keeps running in the background. When you're done, you can turn it off.

**🍎 Mac:** Click the 🦙 in the menu bar and choose **Quit Ollama**. Or type:
```
pkill -f ollama
```

**🪟 Windows:** Right-click the 🦙 in the system tray (bottom-right) and choose **Quit Ollama**.

To check it really stopped, go to **http://localhost:11434** again. The page should **not** load now.

---

## 🆘 Help! Something went wrong

| What you see | What to do |
|--------------|-----------|
| `Connection refused` or `ConnectError` when running an agent | Ollama isn't running. Open the Ollama app (Step 1). |
| `model "qwen3:1.7b" not found` | Download the model: `ollama pull qwen3:1.7b` |
| `No module named 'strands'` | You forgot to turn on the venv. Look for `(venv)`, then see Step 5. |
| `command not found` / `is not recognized` | Close the Terminal, open a new one, and try again. If it still fails, redo the install step for that tool. |
| Windows: `running scripts is disabled` | See the tip in Step 5. |
| Windows: `python` opens the Microsoft Store | Python isn't installed properly. Reinstall it and tick **"Add python.exe to PATH"** (Step 3). |
| The answer is very slow | That's normal! The AI is running on your own computer. Give it a minute. |
| `IndentationError` | Python is fussy about spaces at the start of lines. Check that your lines line up. |

Still stuck? Copy the red error message and ask a grown-up. 🙂
