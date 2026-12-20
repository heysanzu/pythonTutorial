import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

rng = np.random.default_rng(3)
W1 = rng.normal(size=(2, 4))
b1 = np.zeros((1, 4))
W2 = rng.normal(size=(4, 1))
b2 = np.zeros((1, 1))

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

learning_rate = 0.5
for epoch in range(10000):
    hidden = sigmoid(X @ W1 + b1)
    output = sigmoid(hidden @ W2 + b2)

    error = output - y
    d_output = error * output * (1 - output)
    d_hidden = (d_output @ W2.T) * hidden * (1 - hidden)

    W2 -= learning_rate * hidden.T @ d_output
    b2 -= learning_rate * d_output.sum(axis=0, keepdims=True)
    W1 -= learning_rate * X.T @ d_hidden
    b1 -= learning_rate * d_hidden.sum(axis=0, keepdims=True)

    if epoch % 2500 == 0:
        print(f"epoch {epoch} loss {np.mean(error ** 2):.4f}")

print(output.round(3).ravel())
