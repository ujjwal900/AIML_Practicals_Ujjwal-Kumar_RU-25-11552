from sklearn.metrics import confusion_matrix

y_true = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1]

y_pred = [1, 0, 0, 1, 0, 1, 1, 0, 1, 0]

cm = confusion_matrix(y_true, y_pred)

print("Confusion matrix:")
print(cm)

TN, FP, FN, TP = cm.ravel()

print("TP =", TP, "TN =", TN,
      "FP =", FP, "FN =", FN)

total = TP + TN + FP + FN

accuracy = (TP + TN) / total * 100

print("Total samples:", total)

print("Correct predictions (TP + TN):", TP + TN)

print("Accuracy:", round(accuracy, 2), "%")

from sklearn.metrics import accuracy_score

print("Check with sklearn:",
      round(accuracy_score(y_true, y_pred) * 100, 2), "%")