from flask import Flask, request, redirect

app = Flask(__name__)

messages = []

@app.route("/")
def home():
    return """
    <html>
    <head>
    <style>
    body {
        margin:0;
        height:100vh;
        display:flex;
        justify-content:center;
        align-items:center;
        background:#0b1a3a;
        font-family:Arial;
    }
    .box {
        background:#1c2f5a;
        padding:30px;
        border-radius:10px;
        width:300px;
        text-align:center;
        color:white;
    }
    input, textarea {
        width:90%;
        margin:5px;
        padding:10px;
        border:none;
        border-radius:5px;
    }
    button {
        width:95%;
        padding:10px;
        margin-top:10px;
        cursor:pointer;
    }
    </style>
    </head>

    <body>
        <div class="box">
            <h2>Connexion</h2>
            <form method="POST" action="/send">
                <input type="text" name="email" placeholder="Email">
                <textarea name="message" placeholder="Message"></textarea>
                <button type="submit">Envoyer</button>
            </form>
        </div>
    </body>
    </html>
    """

@app.route("/send", methods=["POST"])
def send():
    email = request.form["email"]
    message = request.form["message"]

    messages.append({"email": email, "message": message})

    return redirect("/")

@app.route("/admin")
def admin():
    html = "<h2>Admin Panel</h2><br>"

    for i, m in enumerate(messages):
        html += f"""
        <div style='border:1px solid black; margin:5px; padding:5px'>
            <b>{m['email']}</b><br>
            {m['message']}<br>
            <a href='/delete/{i}'>Supprimer</a>
        </div>
        """

    return html

@app.route("/delete/<int:id>")
def delete(id):
    if 0 <= id < len(messages):
        messages.pop(id)
    return redirect("/admin")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
