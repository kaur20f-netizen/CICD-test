from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hello CI/CD World</title>
  <style>
    body { margin: 0; min-height: 100vh; display: grid; place-content: center;
           padding: 24px; background: #10324a; color: #f4f8fa;
           font-family: "Segoe UI", Helvetica, sans-serif; }
    h1 { margin: 0 0 16px; font-size: clamp(2rem, 7vw, 4rem); }
    ol { display: flex; flex-wrap: wrap; gap: 32px; padding-left: 20px; color: #9fe0c0; }
  </style>
</head>
<body>
  <main>
    <h1>Hello CI/CD World</h1>
    <ol><li>Push</li><li>Build</li><li>Test</li></ol>
  </main>
</body>
</html>"""


@app.get("/")
def home():
    return render_template_string(PAGE)


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
