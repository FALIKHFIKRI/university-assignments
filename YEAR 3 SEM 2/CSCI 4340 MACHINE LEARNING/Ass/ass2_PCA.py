import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Load the dataset
drug_df = pd.read_csv("Ass/drug.csv")

# Select numerical columns
number_cols = ['Age', 'Gender', 'Education', 'Country', 'Ethnicity',
               'Nscore', 'Escore', 'Oscore', 'Ascore', 'Cscore',
               'Impulsive', 'SS']

non_number_cols = ['Alcohol', 'Cannabis', 'Nicotine']  # Example drug columns

# Feature selection: numerical only
df_numeric = drug_df[number_cols]

# Standardize the features
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df_numeric)

# Apply PCA
pca = PCA(n_components=2)  # Reduce to 2 components for visualization
pca_result = pca.fit_transform(scaled_data)

# Create a new DataFrame with PCA components
pca_df = pd.DataFrame(data=pca_result, columns=['PC1', 'PC2'])

# Add drug labels for coloring
pca_df['Alcohol'] = drug_df['Alcohol']

# Plot PCA results colored by Alcohol use
plt.figure(figsize=(10, 6))
sns.scatterplot(x='PC1', y='PC2', hue='Alcohol', data=pca_df, palette='Set2')
plt.title('PCA projection colored by Alcohol use')
plt.show()

# Scree Plot to see variance explained
pca_full = PCA().fit(scaled_data)
plt.figure(figsize=(8, 5))
plt.plot(np.cumsum(pca_full.explained_variance_ratio_), marker='o')
plt.xlabel('Number of Components')
plt.ylabel('Cumulative Explained Variance')
plt.title('Scree Plot')
plt.grid(True)
plt.show()
