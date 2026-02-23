from flask import Flask
import requests

app = Flask(__name__)

@app.route("/")
def hello_world():
    response = requests.get("https://boozeapi.com/api/v1/cocktails")
    
    if response.status_code == 200:
        cocktails = response.json()["data"]
        
        html = """
        <style>
            .galeria { display: flex; flex-wrap: wrap; gap: 10px; }
            .drink { width: 150px; font-size: 12px; }
            img { width: 150px; height: 150px; object-fit: cover; }
        </style>
        <div class="galeria">
        """

        for d in cocktails:
            name = d.get("name", "")
            img = d.get("image_url", "")
            ing = ", ".join([i.get("name", "") for i in d.get("ingredients", [])])
            
            html += f"""
            <div class="drink">
                <img src="{img}">
                <b>{name}</b>
                <p>{ing}</p>
            </div>
            """

        return html + "</div>"
    return "Chyba"

if __name__ == "__main__":
    app.run(debug=True)

