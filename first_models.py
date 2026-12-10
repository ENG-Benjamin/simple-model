from sklearn.tree  import DecisionTreeClassifier
#Training data
#sales, buying cost, other business expenses

X = [
    [100000, 60000, 10000],
    [80000, 50000, 15000],
    [50000, 40000, 15000],
    [40000, 35000, 10000],
    [150000, 90000, 20000],
    [60000, 50000, 15000]
]
#correct results
y = [
    "Profit",
    "Profit",
    "Loss",
    "Loss",
    "Profit",
    "Loss"
]
#Create the model
model=DecisionTreeClassifier(random_state=42)

#train the model
model.fit(X,y)

#enter the trader's financial information

sales = float(input("Enter the total sales: "))
buying_cost = float(input("Enter the buying  cost: "))
expenses = float(input("Enter other business expensees: "))

# make predictions
prediction = model.predict([[sales,buying_cost,expenses]])

print("Business predictions: ",prediction[0])