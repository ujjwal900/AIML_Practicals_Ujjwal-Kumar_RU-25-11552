import pandas as pd

data = {
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8, 2, 6],
    'Attendance': [50, 55, 60, 70, 75, 80, 90, 95, 45, 85],
    'Result': ['Fail', 'Fail', 'Fail', 'Fail', 'Pass',
               'Pass', 'Pass', 'Pass', 'Fail', 'Pass']
}

df = pd.DataFrame(data)
print(df)

X = df[['Study_Hours', 'Attendance']]
y = df['Result']

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

from sklearn.naive_bayes import GaussianNB

model = GaussianNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Actual:", list(y_test))
print("Predicted:", list(y_pred))

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy * 100, "%")

new_student = [[5, 65]]
result = model.predict(new_student)

print("Prediction for new student:", result[0])

probs = model.predict_proba(new_student)

print("Classes:", model.classes_)
print("Probabilities:", probs[0])
