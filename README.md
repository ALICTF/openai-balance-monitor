# OpenAI Cost Tracker 💰

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

A professional, real-time command-line tool to monitor OpenAI API usage costs and account balance. 

## 🌟 Features
* **Real-time Monitoring:** Continuously tracks your OpenAI API balance.
* **Cost Calculation:** Instantly calculates and displays the exact cost deducted after API calls.
* **Secure by Design:** Uses environment variables to keep your Session Token safe, preventing accidental leaks.
* **Lightweight:** Minimal dependencies and easy to run in any terminal.

## 📋 Prerequisites
* Python 3.8 or higher
* An active OpenAI account and session token

## 🚀 Installation

1. Clone this repository:
   ```bash
   git clone [https://github.com/YourUsername/openai-cost-tracker.git](https://github.com/YourUsername/openai-cost-tracker.git)
   cd openai-cost-tracker
   ```

2. Create a virtual environment (Recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Configuration

Set up your environment variable for the OpenAI Session Token:

* **Windows (CMD):**
  ```cmd
  set OPENAI_SESSION_TOKEN=your_token_here
  ```
* **Windows (PowerShell):**
  ```powershell
  $env:OPENAI_SESSION_TOKEN="your_token_here"
  ```
* **Linux/Mac:**
  ```bash
  export OPENAI_SESSION_TOKEN="your_token_here"
  ```

## 💻 Usage

Run the script using Python:
```bash
python tracker.py
```

*Note: The script checks your balance every 30 seconds by default. You can change the `CHECK_INTERVAL` variable inside `tracker.py` to adjust this.*

## ⚠️ Security Warning
**Never hardcode your OpenAI Session Token in the script.** Always use environment variables. Make sure your `.gitignore` includes `.env` to prevent accidental uploads of sensitive data to GitHub.

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
