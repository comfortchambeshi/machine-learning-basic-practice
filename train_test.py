import numpy as np  
import matplotlib.pyplot as plt

# Generate random data with a linear trend of slope 2 and intercept 5
np.random.seed(2)

# Generate random data with a linear trend of slope 2 and intercept 5
x = np.random.normal(3, 1, 100)

y = np.random.normal(150, 40, 100) / x


#Train set
train_x = x[:80]
train_y = y[:80]

#Test set
test_x = x[80:]
test_y = y[80:]

#Create a model
mymodel = np.poly1d(np.polyfit(train_x, train_y, 4))
myline = np.linspace(0, 6, 100)


plt.scatter(test_x, test_y)
plt.plot(myline, mymodel(myline))
plt.show()