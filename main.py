from webbrowser import open
from flask import Flask

app=Flask(__name__)

@app.route('/')
def rickroll():
    open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    return "Rickrolling..."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)