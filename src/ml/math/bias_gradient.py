from ml.math.forward import forward
from ml.math.loss import mse
import copy
def biasGrad(inputs, weights, biases, expected, originalLoss, epsilon):
    newBias = copy.deepcopy(biases)
    newLoss = []
    for i in range(len(biases)):
        for b in range(len(biases[i])):
            newBias[i][b] += epsilon
            
            nPrediction = forward(inputs, weights, newBias)
            loss = mse(expected, nPrediction)
            newLoss.append(loss)
            newBias[i][b] -= epsilon
    return lossGrad(biases, newLoss,originalLoss, epsilon)

def updateBiases(biases, lr, gradients):
    response = copy.deepcopy(biases)
    for i in range(len(response)):
            for j in range(len(response[i])):
                response[i][j] = (biases[i][j] - (lr * gradients[i][j])) 
    return response

def lossGrad(biases, newLoss, ogLoss, epsilon):
    response = copy.deepcopy(biases)
    losses = []
    for i in range(len(newLoss)):
        nloss = (newLoss[i] - ogLoss) / epsilon
        losses.append(nloss)
    k = 0
    for i in range(len(response)):
        for j in range(len(response[i])):
            response[i][j] = losses[k]
            k+=1
    return response

