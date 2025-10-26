from flask import Flask, render_template_string, request, redirect, url_for
import hashlib
import datetime

app = Flask(_name_)
-
class Block:
    def _init_(self, index, timestamp, date, mood, note, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.date = date
        self.mood = mood
        self.note = note
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = (str(self.index) + str(self.timestamp) +
                self.date + self.mood + self.note + self.previous_hash)
        return hashlib.sha256(data.encode()).hexdigest()


class Blockchain:
    def _init_(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, str(datetime.datetime.now()), "GENESIS", "Neutral", "First Diary Entry", "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, date, mood, note):
        last_block = self.get_last_block()
        new_index = last_block.index + 1
        new_block = Block(new_index, str(datetime.datetime.now()), date, mood, note, last_block.hash)
        self.chain.append(new_block)


<!DOCTYPE html>
<html>
<head>
    <title>📝 Digital Diary Blockchain</title>
    <style>
        body { font-family: Arial; background: #f2f2f2; padding: 20px; }
        h1 { color: #333; }
        form { background: white; padding: 15px; border-radius: 10px; box-shadow: 0 0 10px #bbb; margin-bottom: 20px; }
        input, select, textarea { width: 100%; padding: 10px; margin: 5px 0; border-radius: 5px; border: 1px solid #ccc; }
        button { background: #333; color: white; border: none; padding: 10px 15px; border-radius: 5px; cursor: pointer; }
        button:hover { background: #555; }
        .block { background: white; margin-top: 15px; padding: 10px; border-radius: 10px; box-shadow: 0 0 10px #ccc; }
        .happy { color: green; }
        .sad { color: red; }
        .neutral { color: orange; }
    </style>
</head>
<body>
    <h1>📝 Digital Diary Blockchain</h1>

    <form method="POST" action="/add">
        <label>Date:</label>
        <input type="date" name="date" required>

        <label>Mood:</label>
        <select name="mood" required>
            <option value="Happy">😊 Happy</option>
            <option value="Sad">😢 Sad</option>
            <option value="Neutral">😐 Neutral</option>
        </select>

        <label>Note:</label>
        <textarea name="note" required placeholder="Write your thoughts..."></textarea>

        <button type="submit">Add Diary Entry</button>
    </form>

    <h2>📖 Diary Blockchain Ledger</h2>
    {% for block in chain %}
    <div class="block">
        <b>Block Index:</b> {{ block.index }}<br>
        <b>Timestamp:</b> {{ block.timestamp }}<br>
        <b>Date:</b> {{ block.date }}<br>
        <b>Mood:</b> 
        {% if block.mood == "Happy" %}
            <span class="happy">😊 {{ block.mood }}</span>
        {% elif block.mood == "Sad" %}
            <span class="sad">😢 {{ block.mood }}</span>
        {% else %}
            <span class="neutral">😐 {{ block.mood }}</span>
        {% endif %}<br>
        <b>Note:</b> {{ block.note }}<br>
        <b>Previous Hash:</b> {{ block.previous_hash }}<br>
        <b>Hash:</b> {{ block.hash }}<br>
    </div>
    {% endfor %}
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, chain=blockchain.chain)

@app.route("/add", methods=["POST"])
def add():
    date = request.form["date"]
    mood = request.form["mood"]
    note = request.form["note"]
    blockchain.add_block(date, mood, note)
    return redirect(url_for("home"))

if _name_ == "_main_":
    app.run(debug=True)