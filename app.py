from flask import Flask, render_template, jsonify
import os

app = Flask(__name__)

@app.route("/")
def domov():
    return render_template("index.html")

@app.route("/get_images/<model>/<farba>")
def get_images(model, farba):
    folder_name = f"{model}-{farba}"
    folder_path = os.path.join("static", folder_name)
    print("Hľadám priečinok:", folder_path)

    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        
        images = sorted([f for f in os.listdir(folder_path) if f.lower().endswith((".jpg", ".jpeg", ".png"))])
        image_paths = [f"/static/{folder_name}/{img}" for img in images]
        print("Našiel obrázky:", image_paths)
        return jsonify(image_paths)
    else:
        print("Priečinok neexistuje alebo je prázdny!")
        return jsonify([])

if __name__ == "__main__":
    app.run(debug=True)

