import pandas as pd

data = {
    'Income': [25, 30, 45, 60, 80, 35, 50, 90,
               28, 70, 40, 55, 22, 85, 48, 33],

    'CreditScore': [580, 600, 680, 720, 760, 640,
                    700, 780, 590, 650, 630, 710,
                    560, 790, 660, 610],

    'Approved': [0, 0, 1, 1, 1, 1, 1, 1,
                 0, 0, 0, 1, 0, 1, 1, 0]
}

df = pd.DataFrame(data)

def predict_loan(income, credit):

    if income >= 40 and credit >= 650:
        return 1

    return 0

df['Predicted'] = [
    predict_loan(i, c)
    for i, c in zip(df['Income'], df['CreditScore'])
]

print(df)

from sklearn.metrics import confusion_matrix

y_true = df['Approved']
y_pred = df['Predicted']

cm = confusion_matrix(y_true, y_pred)

TN, FP, FN, TP = cm.ravel()

print("TP =", TP, "TN =", TN,
      "FP =", FP, "FN =", FN)

precision = TP / (TP + FP)

recall = TP / (TP + FN)

f1 = 2 * precision * recall / (precision + recall)

print("Precision: %.2f" % precision)
print("Recall: %.2f" % recall)
print("F1-score: %.2f" % f1)

from sklearn.metrics import precision_score, recall_score, f1_score

print("Check with sklearn:",
      round(precision_score(y_true, y_pred), 2),
      round(recall_score(y_true, y_pred), 2),
      round(f1_score(y_true, y_pred), 2))