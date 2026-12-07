from sklearn.linear_model import LogisticRegression
 
x = [
    [25000, 500],
    [30000, 550],
    [40000, 600],
    [50000, 650],
    [60000, 700],
    [80000, 750],
]
y = [0, 0, 0, 1, 1, 1]
model = LogisticRegression()
model.fit(x, y)
 
new_customer = [[55000, 680]]
 
prediction = model.predict(new_customer)
probability = model.predict_proba(new_customer)
 
# Convert 0/1 into meaningful message
if prediction[0] == 1:
    print("Prediction: ", prediction[0])
    print("Load Status: Approved")
else:
    print("Prediction: ", prediction[0])
    print("Loan Status: Rejected")
 
print("Probability of Rejection: ", probability[0][0])
print("Probability of Approal: ", probability[0][1])
print("Probability: ", probability[0])