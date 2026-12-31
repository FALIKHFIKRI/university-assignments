import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import classification_report, confusion_matrix

# Define column names
column_names = ['ID', 'Diagnosis'] + [f'Feature_{i}' for i in range(1, 31)]

# Load the dataset
df = pd.read_csv('wdbc.data', header=None, names=column_names)

# Check the first few rows of the dataset to verify the structure
print("First 5 rows of the dataset:")
print(df.head())

# Check the column names to ensure 'Diagnosis' is correctly loaded
print("Columns in the dataset:")
print(df.columns)

# Check if 'Diagnosis' is in the DataFrame
if 'Diagnosis' not in df.columns:
    raise KeyError("'Diagnosis' column is missing in the dataset")

# Drop the ID column since it's not useful for prediction
df.drop('ID', axis=1, inplace=True)

# Convert 'Diagnosis' to binary (M=1 for Malignant, B=0 for Benign)
df['Diagnosis'] = df['Diagnosis'].map({'M': 1, 'B': 0})

# Split the data into features (X) and target (y)
X = df.drop('Diagnosis', axis=1)
y = df['Diagnosis']

# Split the dataset into training and test sets (70% train, 30% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Standardize the features using StandardScaler
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Create an ANN model using MLPClassifier
mlp = MLPClassifier(hidden_layer_sizes=(30, 30), max_iter=1000, activation='relu', solver='adam', random_state=42)

# Train the model on the training data
mlp.fit(X_train, y_train)

# Make predictions on the test set
y_pred = mlp.predict(X_test)

# Evaluate the model
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Visualize the feature relationships using Seaborn pairplot
sns.pairplot(df.iloc[:, :6], hue='Diagnosis')

# Show the plot
plt.show()


import pickle

# After training your model
# Save the model to a file
with open('breast_cancer_model.pkl', 'wb') as file:
    pickle.dump(mlp, file)