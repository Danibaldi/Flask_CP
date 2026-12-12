from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

cats = [
    {"id": 1, "name": "Барсик", "breed": "Мейн-кун", "age": 3, "description": "Любит рыбу и сидеть на окне"},
    {"id": 2, "name": "Мурка", "breed": "Британская", "age": 5, "description": "Спит 20 часов в сутки"},
    {"id": 3, "name": "Симба", "breed": "Дворовый", "age": 1, "description": "Самый заводной"},
]
next_id = 4


@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    result = cats
    if query:
        result = [c for c in cats if query in c["name"].lower()]
    return render_template("index.html", cats=result, query=query)


@app.route("/add", methods=["GET", "POST"])
def add_cat():
    global next_id
    if request.method == "POST":
        cats.append({
            "id": next_id,
            "name": request.form["name"].strip(),
            "breed": request.form["breed"].strip(),
            "age": request.form["age"].strip(),
            "description": request.form["description"].strip(),
        })
        next_id += 1
        return redirect(url_for("index"))
    return render_template("add_cat.html")


@app.route("/edit/<int:cat_id>", methods=["GET", "POST"])
def edit_cat(cat_id):
    cat = next((c for c in cats if c["id"] == cat_id), None)
    if cat is None:
        return redirect(url_for("index"))
    if request.method == "POST":
        cat["name"] = request.form["name"].strip()
        cat["breed"] = request.form["breed"].strip()
        cat["age"] = request.form["age"].strip()
        cat["description"] = request.form["description"].strip()
        return redirect(url_for("index"))
    return render_template("edit_cat.html", cat=cat)


@app.route("/delete/<int:cat_id>", methods=["POST"])
def delete_cat(cat_id):
    global cats
    cats = [c for c in cats if c["id"] != cat_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
