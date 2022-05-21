# blueprint_app.py
from quart import Quart
from blueprints import teams

app = Quart(__name__)
app.register_blueprint(teams)

@app.route("/api")
def my_microservice():
    return {"Hello": "World!"}

if __name__ == "__main__":
    app.run()