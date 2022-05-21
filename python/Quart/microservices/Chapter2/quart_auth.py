    # quart_auth.py
from quart import Quart, request

app = Quart(__name__)

@app.route("/")
def auth():
    print("Quart's Authorization information")
    print(request.authorization)
    return ""

if __name__ == "__main__":
    app.run()


    # Run it like this in other terminal curl http://localhost:5000/ --user alice:password