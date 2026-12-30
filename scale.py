import pandas as pd
from sklearn import linear_model
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

#Read CSV data
df = pd.read_csv("invalid_data.csv")

#Select independent variables and dependent variable
X = df[["Weight", "Volume"]]
y = df["CO2"]

#scaled data using StandardScaler
transformedX = scaler.fit_transform(X)

#We predict the CO2 emissions for a new data point using the scaled data

regr = linear_model.LinearRegression()
regr.fit(transformedX, y)
scaled = scaler.transform([[2300, 1.3]])

predictCO2 = regr.predict(scaled)
print(predictCO2)