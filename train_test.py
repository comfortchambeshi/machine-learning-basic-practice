import numpy as np  
import matplotlib.pyplot as plt

# Generate random data with a linear trend of slope 2 and intercept 5
np.random.seed(2)

# Generate random data with a linear trend of slope 2 and intercept 5
x = np.random.normal(3, 1, 100)

y = np.random.normal(150, 40, 100) / x


#Test set
train_x = x[:80]
train_y = y[:80]
test_x = x[80:]
test_y = y[80:]

plt.scatter(train_x, train_y)
plt.show()