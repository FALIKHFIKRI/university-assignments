import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.decomposition import PCA

# Load dataset
df = pd.read_csv("Ass/drug.csv")

# Drop ID column
df = df.drop(columns=["ID"])

# Choose numerical columns only
numerical_df = df.select_dtypes(include=["float64", "int64"])

# Add the 'Alcohol' target column to the plot (keep as string)
numerical_df["Alcohol"] = df["Alcohol"]

# Normalize numerical features (excluding target)
features_to_scale = numerical_df.drop(columns=["Alcohol"])
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features_to_scale)

# Create scaled DataFrame
scaled_df = pd.DataFrame(scaled_features, columns=features_to_scale.columns)
scaled_df["Alcohol"] = df["Alcohol"]  # Add Alcohol back for hue

# Plot Pairplot
sns.set(style="ticks", font_scale=0.8)
pairplot = sns.pairplot(scaled_df, hue="Alcohol", diag_kind="hist", plot_kws={"alpha": 0.6, "s": 30})
pairplot.fig.suptitle("Pair Plot of All Features Colored by Alcohol Usage", y=1.02)
plt.show()

# Feature Selection using SelectKBest
X = scaled_df.drop(columns=["Alcohol"])
y = df["Alcohol"]  # Target label

# Select top 5 features
selector = SelectKBest(score_func=f_classif, k=5)
X_selected = selector.fit_transform(X, y)

selected_features = X.columns[selector.get_support()].tolist()
print("Selected features:", selected_features)

# PCA for dimensionality reduction
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

# Convert to DataFrame for plotting
pca_df = pd.DataFrame(X_pca, columns=["PC1", "PC2"])
pca_df["Alcohol"] = y

# Plot PCA result
sns.scatterplot(data=pca_df, x="PC1", y="PC2", hue="Alcohol", alpha=0.7)
plt.title("PCA: Feature Extraction (2 Components)")
plt.show()