import pandas as pd 
from sklearn import linear_model

#Read CSV data
df = pd.read_csv("data_multiple.csv")

#Select independent variables and dependent variable
X = df[["Weight", "Volume"]]
y = df["CO2"]


#Create linear regression model
regr = linear_model.LinearRegression()
regr.fit(X, y)


#Predict CO2 emissions for a new data point 
predictCO2 = regr.predict([[2300, 2300]])

print(predictCO2)