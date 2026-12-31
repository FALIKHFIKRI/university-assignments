# i. Read the dataset
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Load the dataset
df = pd.read_csv("banknotes.csv")

# ii. Pair plot to see relationships
sns.pairplot(df, hue='class')
plt.title("Pair Plot of Banknotes Data")  # iii. Display the pair plot
plt.show()

# iv. Describe the data
print("Dataset Description:")
print(df.describe())

# v. Count the number of observations per class
print("\nClass distribution:")
print(df['class'].value_counts())

# vi. Design Deep Learning Model

# 1. Import already done above
# 2. Preparing the data

X = df.drop('class', axis=1)
y = df['class']

# Normalize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.33, random_state=42)

# 4. Create the model
model = Sequential()
model.add(Dense(8, input_dim=X.shape[1], activation='tanh'))
model.add(Dense(8, activation='tanh'))
model.add(Dense(1, activation='sigmoid'))  # binary classification

# Compile the model
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# 5. Train the model
history = model.fit(X_train, y_train, validation_data=(X_test, y_test), epochs=50, batch_size=10, verbose=1)

# vii. Evaluate performance

# Accuracy plot
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Train Accuracy')
plt.plot(history.history['val_accuracy'], label='Test Accuracy')
plt.title("Training and Testing Accuracy")
plt.xlabel("Epochs")
plt.ylabel("Accuracy")
plt.legend()

# Loss plot
plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Train Loss')
plt.plot(history.history['val_loss'], label='Test Loss')
plt.title("Training and Testing Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()

plt.tight_layout()
plt.show()
