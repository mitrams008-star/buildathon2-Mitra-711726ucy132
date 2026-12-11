<!DOCTYPE html>
<html>
<head><title>Guestbook</title>  <style>
    form { display: flex; flex-direction: column; gap: 10px; max-width: 400px; }
  </style></head>
<body>
  <h1>📖 Buildathon Guestbook</h1>
  <p><a href="/about">About</a> · <a href="/hello/Buildathon">Say hello</a></p>
  <form action="/sign" method="post">
  <input name="name" placeholder="Your name" required>
  <textarea name="message" placeholder="Write something nice…" required></textarea>
  <button type="submit">Sign the guestbook</button>
  </form>
  <h2>Messages ({{ messages|length }})</h2>
  {% for m in messages|reverse %}
  <p><strong>{{ m.name }}</strong>: {{ m.message }}</p>
  {% else %}
  <p>No messages yet. Be the first!</p>
  {% endfor %}
</body>
</html>



app.py

from flask import Flask,render_template,request,redirect

app = Flask(__name__)
messages = []


@app.route("/")
def home():
     return render_template("index.html", messages=messages)

@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"

@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=8000)


