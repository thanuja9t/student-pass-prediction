import pandas as pd
from sklearn.model_selection import train_test_split
data= pd.read_csv("student_data.csv")
print(data)
X=data[["Hours","Attendance"]]
Y=data["Pass"]
print(X)
print(Y)
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.4, random_state=42
)

print("\nTraining Data:")
print(X_train)

print("\nTesting Data:")
print(X_test)