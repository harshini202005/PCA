import matplotlib.pyplot as plt
import pickle
import numpy as np

with open('pca_model.pkl', 'rb') as f:
    scaler, pca, countries, components = pickle.load(f)

top_n = 10
top_countries = countries[:top_n]
pc1_values = components[:top_n, 0]
pc2_values = components[:top_n, 1]

bar_width = 0.35
index = np.arange(top_n)

plt.figure(figsize=(12, 6))
plt.bar(index, pc1_values, bar_width, label='PC1', color='skyblue')
plt.bar(index + bar_width, pc2_values, bar_width, label='PC2', color='salmon')

plt.xlabel('Countries', fontsize=12)
plt.ylabel('Component Value', fontsize=12)
plt.title('PC1 and PC2 values for top 10 countries', fontsize=14)
plt.xticks(index + bar_width / 2, top_countries, rotation=45, ha='right')
plt.legend()
plt.tight_layout()

plt.savefig('static/pca_plot.png')
plt.show()
