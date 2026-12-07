from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

x = [[1],[2],[3],[4],[5],
     [6],[7],[8],[9],[10],
     [11],[12],[13],[14],[15]]

y = [0,0,0,0,0,
     0,0,1,1,1,
     1,1,1,1,1]

x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

model = LogisticRegression()

model.fit(x_train, y_train)

y_pred = model.predict(x_test)

print("X_Test :", x_test)
print("Actual :", y_test)
print("Predicted :", y_pred)

new_value = [[8.1]]

print("New value :", new_value)

prediction = model.predict(new_value)

if prediction[0] == 1:
    print("Result : Yes")
else:
    print("Result : No")
