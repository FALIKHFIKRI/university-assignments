from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Given dataset
actual = np.array([0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0])
predicted = np.array([0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0])

# i. Construct the confusion matrix
cm = confusion_matrix(actual, predicted)
print("Confusion Matrix:\n", cm)

# Visualizing the confusion matrix
plt.figure(figsize=(5,4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Pred 0', 'Pred 1'], yticklabels=['Actual 0', 'Actual 1'])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")
plt.show()

# ii. Calculate evaluation metrics
accuracy = accuracy_score(actual, predicted)
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)  # Sensitivity
specificity = cm[0, 0] / (cm[0, 0] + cm[0, 1])  # TN / (TN + FP)

print(f"Accuracy: {accuracy:.2f}")
print(f"Precision: {precision:.2f}")
print(f"Recall (Sensitivity): {recall:.2f}")
print(f"Specificity: {specificity:.2f}")

# iii. Calculate F1-Score
f1 = f1_score(actual, predicted)
print(f"F1-Score: {f1:.2f}")

# iv. Model Performance Explanation
performance_explanation = """
The confusion matrix shows the number of correct and incorrect classifications:
- True Positives (TP): {}
- False Positives (FP): {}
- True Negatives (TN): {}
- False Negatives (FN): {}

The accuracy is {:.2f}, meaning the model correctly classifies {:.0f}% of the data.
The precision of {:.2f} means when the model predicts 1, it is correct {:.0f}% of the time.
The recall (sensitivity) of {:.2f} indicates it correctly identifies {:.0f}% of actual positives.
The specificity of {:.2f} means it correctly identifies {:.0f}% of actual negatives.
The F1-Score of {:.2f} balances precision and recall.
""".format(cm[1, 1], cm[0, 1], cm[0, 0], cm[1, 0], accuracy, accuracy*100, precision, precision*100, recall, recall*100, specificity, specificity*100, f1)
print(performance_explanation)

# v. Suggestions to improve F1-Score
improvement_suggestions = """
To improve the F1-Score:
1. Balance the dataset if it's imbalanced by using oversampling or undersampling.
2. Tune the decision threshold to optimize precision-recall trade-off.
3. Use a more complex model (e.g., ensemble methods) if the dataset allows.
4. Feature engineering: Create better features to improve classification.
5. Use hyperparameter tuning (e.g., GridSearchCV) to find the best model parameters.
6. Collect more training data to help the model generalize better.
7. Use regularization techniques to reduce overfitting.
"""
print(improvement_suggestions)
