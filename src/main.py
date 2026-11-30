from ml.math.forward import forward
from ml.math.loss import mse
from ml.math.gradient import gradient
from ml.math.optimizer import updateWeights
from ml.math.bias_gradient import biasGrad

def main():
    inputs = [2, 3]
    weights = [[[0.5, 0.8], [0.2, 0.4]],[[0.3, 0.7]]]
    biases = [[1, 0.5],[0.5]]
    expected = [5.0]

    prediction = forward(inputs, weights, biases)
    loss = mse(expected, prediction)
    grad = gradient(inputs, weights, biases, expected, loss)
    newW = updateWeights(weights, grad, 0.01)
    newPrediction = forward(inputs, newW, biases)
    newloss = mse(expected, newPrediction)
    newgrad = gradient(inputs, newW, biases, expected, newloss)
    newBias = biasGrad(inputs, weights, biases, expected, loss, 0.01)
    print(newBias)
    
if __name__ == "__main__":
    main()