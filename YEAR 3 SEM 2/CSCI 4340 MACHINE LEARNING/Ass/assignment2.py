import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler

plt.rcParams['figure.figsize'] = (10, 5)

# Load your dataset
drug_df = pd.read_csv("Ass/drug.csv")

# Display first few rows and basic stats
print(drug_df.head())
print(drug_df.describe())

# -------------------------------
# Step 1: Feature Selection
# -------------------------------

# Select numerical features for analysis
number_cols = ['Age', 'Gender', 'Education', 'Country', 'Ethnicity',
               'Nscore', 'Escore', 'Oscore', 'Ascore', 'Cscore',
               'Impulsive', 'SS']

# Select a few drug use columns for non-numerical analysis
non_number_cols = ['Alcohol', 'Cannabis', 'Nicotine']

# Combine selected features into a new DataFrame
df_selected = drug_df[number_cols + non_number_cols]

# Show first few rows
print(df_selected.head())

# -------------------------------
# Step 2: Pairplot for Selected Drugs
# -------------------------------

# Visualize pairwise distributions of numeric features, colored by Alcohol use
sns.pairplot(df_selected, hue='Alcohol', diag_kind='hist')
plt.suptitle("Pairplot by Alcohol Use", y=1.02)
plt.show()

# -------------------------------
# Step 3: Dimensionality Reduction with t-SNE
# -------------------------------

# Drop categorical (non-numeric) drug use labels
df_numeric = df_selected.drop(columns=non_number_cols)

# Standardize numerical data
scaler = StandardScaler()
df_scaled = scaler.fit_transform(df_numeric)

# Apply t-SNE
tsne = TSNE(learning_rate=50, perplexity=30, random_state=0)
tsne_features = tsne.fit_transform(df_scaled)

# Add the t-SNE dimensions to the original DataFrame
df_selected['x'] = tsne_features[:, 0]
df_selected['y'] = tsne_features[:, 1]

# Visualize t-SNE results by different drug use labels
for drug in non_number_cols:
    plt.figure()
    sns.scatterplot(x='x', y='y', hue=drug, data=df_selected, palette='Set2')
    plt.title(f"t-SNE visualization by {drug} use")
    plt.show()
