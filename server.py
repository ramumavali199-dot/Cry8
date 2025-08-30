from flask import Flask
import threading
import src.main as main  # Import your bot's main.py

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

def run_bot():
    # Run your bot logic from src/main.py
    if hasattr(main, "main"):
        main.main()
    else:
        import importlib
        importlib.reload(main)

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(host="0.0.0.0", port=8000)
