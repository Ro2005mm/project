import numpy as np

def tanh(x):
    return np.tanh(x)

X = np.array([[0.6],
              [-0.3]])

W1 = np.random.uniform(-0.5, 0.5, (1, 2))
W2 = np.random.uniform(-0.5, 0.5, (1, 1))

b1 = 0.5
b2 = 0.7

Z1 = np.dot(W1, X) + b1
A1 = tanh(Z1)

Z2 = np.dot(W2, A1) + b2
A2 = tanh(Z2)

print("Network Output:", A2[0][0])