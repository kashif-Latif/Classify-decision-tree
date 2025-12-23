import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.tree import DecisionTreeRegressor

Af = pd.read_csv("linear_regression_dataset.csv")

X = Af.drop("bill", axis=1)
Y = Af["bill"]

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

model = DecisionTreeRegressor()
model.fit(X_train, Y_train)

Y_prd = model.predict(X_test)

accuracy = r2_score(Y_test, Y_prd) * 100
print("Accuracy (R² Score) = {:.2f}%".format(accuracy))


F = float(input("Enter your number of fans: "))
Ac = float(input("Enter your number of ACs: "))
Lig = float(input("Enter the number of lights: "))
Us_h = float(input("Enter the usage hours: "))
M = float(input("Enter the number of members: "))

sample = [[F, Ac, Lig, Us_h, M]]

pred_bill = model.predict(sample)[0]
print("\nPredicted Monthly Bill:", round(pred_bill), "PKR")

new_row = pd.DataFrame([[F, Ac, Lig, Us_h, M, pred_bill]], columns=Af.columns)

Af = pd.concat([Af, new_row], ignore_index=True)
Af.to_csv("linear_regression_dataset.csv", index=False)

print("\nNew data added to dataset.")
