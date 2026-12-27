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

from sklearn.preprocessing import MinMaxScaler

minmax = MinMaxScaler()

X_minmax = pd.DataFrame(
    minmax.fit_transform(X),
    columns=X.columns
)

print("Min-Max Scaled Data:")
print(X_minmax)

from sklearn.preprocessing import StandardScaler

print("Original min/max per feature:")
print(X.agg(['min', 'max']))

scaler = StandardScaler()

X_std = pd.DataFrame(
    scaler.fit_transform(X),
    columns=X.columns
)

print("Standardized min/max per feature:")
print(X_std.agg(['min', 'max']).round(2))

print("Min-Max -> min:", X_minmax.min().values,
      "max:", X_minmax.max().values)

print("Standard -> mean:", X_std.mean().round(2).values,
      "std:", X_std.std(ddof=0).round(2).values)

comparison = pd.concat([
    X,
    X_minmax.add_suffix('_MinMax'),
    X_std.add_suffix('_Std')
], axis=1)

print(comparison.round(2))
