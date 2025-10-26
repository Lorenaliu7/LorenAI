from flask import Flask, render_template, request, jsonify
import subprocess
import json

app = Flask(__name__)

def ollama_chat(prompt):
    try:
        # Führt den Ollama-Befehl aus und gibt die Antwort als Text zurück
        result = subprocess.run(
            ["ollama", "run", "phi3:mini"],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=60
        )

        output = result.stdout.decode("utf-8").strip()
        if not output:
            output = "Keine Antwort erhalten 😕"
        return output

    except subprocess.TimeoutExpired:
        return "⚠️ Zeitüberschreitung bei der Antwort."
    except Exception as e:
        return f"❌ Fehler: {e}"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.json.get("message", "")
    if not user_input:
        return jsonify({"reply": "Bitte schreibe etwas."})

    answer = ollama_chat(user_input)
    return jsonify({"reply": answer})

if __name__ == "__main__":
    app.run(debug=True)
