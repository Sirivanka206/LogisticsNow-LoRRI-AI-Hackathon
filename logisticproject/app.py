from flask import Flask, render_template, request, redirect, url_for
from negotiation_agent import negotiate

app = Flask(__name__)

# Example freight loads (Marketplace)
loads = [
    {
        "id": 1,
        "pickup": "Chennai",
        "delivery": "Bangalore",
        "weight": 10,
        "max_price": 12000
    },
    {
        "id": 2,
        "pickup": "Mumbai",
        "delivery": "Delhi",
        "weight": 15,
        "max_price": 20000
    },
    {
        "id": 3,
        "pickup": "Hyderabad",
        "delivery": "Chennai",
        "weight": 8,
        "max_price": 9000
    }
]

# Homepage
@app.route("/", methods=["GET","POST"])
def index():

    rounds = []
    result = None

    if request.method == "POST":

        shipper = int(request.form["shipper"])
        carrier = int(request.form["carrier"])

        rounds, result = negotiate(shipper, carrier)

    return render_template("index.html", rounds=rounds, result=result)


# Freight Marketplace
@app.route("/marketplace")
def marketplace():
    return render_template("marketplace.html", loads=loads)


# Accept load
@app.route("/accept/<int:load_id>")
def accept(load_id):

    selected = None

    for load in loads:
        if load["id"] == load_id:
            selected = load

    return render_template("dashboard.html", load=selected)


if __name__ == "__main__":
    app.run(debug=True)