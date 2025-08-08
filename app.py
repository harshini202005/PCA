from flask import Flask, render_template
import pickle
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route("/")
def index():
    with open("pca_model.pkl", "rb") as f:
        scaler, pca, countries, components = pickle.load(f)

    # Take first 10 countries and their PCA values
    data = []
    for i in range(10):
        data.append({
            "country": countries[i],
            "pc1": round(components[i][0], 2),
            "pc2": round(components[i][1], 2)
        })

    # --- Bar Plot for PC1 and PC2 ---
    countries_10 = [d['country'] for d in data]
    pc1_vals = [d['pc1'] for d in data]
    pc2_vals = [d['pc2'] for d in data]

    plt.figure(figsize=(10, 6))
    x = range(len(countries_10))
    width = 0.35
    plt.bar(x, pc1_vals, width=width, label='PC1', color='skyblue')
    plt.bar([i + width for i in x], pc2_vals, width=width, label='PC2', color='salmon')
    plt.xlabel("Country")
    plt.ylabel("Component Value")
    plt.title("PCA Bar Chart for First 10 Countries")
    plt.xticks([i + width/2 for i in x], countries_10, rotation=45, ha='right')
    plt.legend()
    plt.tight_layout()

    # Save chart to static folder
    chart_path = os.path.join("static", "pca_chart.png")
    plt.savefig(chart_path)
    plt.close()

    return render_template("index.html", data=data)
    
if __name__ == "__main__":
    app.run(debug=True)
