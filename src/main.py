from ml.math.forward import forward
from ml.math.loss import mse
from ml.math.gradient import gradient
from ml.math.optimizer import updateWeights
from ml.math.bias_gradient import biasGrad, updateBiases
import random
import copy
def main():
    

    random.seed(42)

    inputs = [
        random.uniform(1, 10)
        for _ in range(12)
    ]

    architecture = [12, 16, 12, 8, 4]

    weights = [
        [
            [
                random.uniform(-0.1, 0.1)
                for _ in range(architecture[layer])
            ]
            for _ in range(architecture[layer + 1])
        ]
        for layer in range(len(architecture) - 1)
    ]

    biases = [
        [
            random.uniform(-0.1, 0.1)
            for _ in range(architecture[layer + 1])
        ]
        for layer in range(len(architecture) - 1)
    ]

    expected = [2.5, 1.8, 3.2, 4.0]
    bestloss = 10
    bestparams = None
    for i in range(1000):
        prediction = forward(inputs, weights, biases)
        loss = mse(expected, prediction)
        grad = gradient(inputs, weights, biases, expected, loss)
        BiasG = biasGrad(inputs, weights, biases, expected, loss, 0.001)
        weights = updateWeights(weights, grad, 0.001)
        biases = updateBiases(biases, 0.001, BiasG)
        prediction = forward(inputs, weights, biases)
        loss = mse(expected, prediction)
        if bestloss > loss:
            bestloss = loss
            bestparams = copy.deepcopy([weights, biases])
    weights, biases = bestparams

    print("Melhor loss:", bestloss)
    print("Melhor previsão:", forward(inputs, weights, biases))
if __name__ == "__main__":
    main()