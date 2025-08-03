from flask import Flask, render_template, request, redirect
import csv
import datetime

app = Flask(__name__)

@app.route("/")
def menu():
    drinks = []
    with open("menu.csv", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            drinks.append({"name": row[0], "price": row[1]})
    return render_template("menu.html", drinks=drinks)

@app.route("/order", methods=["POST"])
def order():
    table = request.form.get("table")
    notes = request.form.get("notes")
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    items = []

    i = 1
    while True:
        item = request.form.get(f"item_{i}")
        price = request.form.get(f"price_{i}")
        qty = request.form.get(f"quantity_{i}")
        if not item:
            break
        try:
            qty = int(qty)
        except:
            qty = 0
        if qty > 0:
            items.append((item, int(price), qty))
        i += 1

    with open("orders.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for item_name, item_price, qty in items:
            writer.writerow([timestamp, table, item_name, item_price, qty, notes])

    return redirect("/thanks")

@app.route("/thanks")
def thanks():
    return render_template("thanks.html")

@app.route("/admin")
def admin():
    orders = []
    try:
        with open("orders.csv", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                orders.append(row)
    except FileNotFoundError:
        pass
    return render_template("admin.html", orders=orders)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
