import numpy as np

array = np.random.randint(1, 51, size=(10, 10))
import matplotlib.pyplot as plt

plt.plot(array)
plt.title('Random Array Line Chart')
plt.xlabel('Index')
plt.ylabel('Value')
plt.legend([f'Row {i}' for i in range(array.shape[0])], loc='best')
plt.show()
