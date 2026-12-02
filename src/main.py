from ml.math.forward import forward
from ml.math.loss import mse
from ml.math.gradient import gradient
from ml.math.optimizer import updateWeights
from ml.math.bias_gradient import biasGrad, updateBiases
import random
import copy
import csv
import zipfile

def main():
    

    def prepareDataset(zip_path):
        with zipfile.ZipFile(zip_path, "r") as archive:
            csv_name = archive.namelist()[0]

            with archive.open(csv_name) as file:
                rows = list(csv.reader(
                    line.decode("utf-8")
                    for line in file
                ))

        dataset = []

        for i in range(len(rows) - 1):
            current = rows[i]
            next_candle = rows[i + 1]

            current_close = float(current[4])

            inputs = [
                float(current[1]) / current_close,
                float(current[2]) / current_close,
                float(current[3]) / current_close,
                1.0
            ]

            expected = [
                float(next_candle[1]) / current_close,
                float(next_candle[4]) / current_close
            ]

            dataset.append((inputs, expected))

        return dataset


    dataset = prepareDataset("../data/raw/btc/btcdata.zip")
    random.seed(42)

    architecture = [4, 16, 12, 8, 2]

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
    inputs, expected = dataset[0]

    prediction = forward(inputs, weights, biases)

    print("Inputs:", inputs)
    print("Expected:", expected)
    print("Prediction inicial:", prediction)
    print("Loss inicial:", mse(expected, prediction))

    for epoch in range(2):
        total_loss = 0

        for index, (inputs, expected) in enumerate(dataset[:10]):
            prediction = forward(inputs, weights, biases)
            loss = mse(expected, prediction)

            grad = gradient(inputs, weights, biases, expected, loss)
            BiasG = biasGrad(inputs, weights, biases, expected, loss, 0.001)

            weights = updateWeights(weights, grad, 0.001)
            biases = updateBiases(biases, 0.001, BiasG)

            total_loss += loss

        print("Loss médio:", total_loss / 10)


    print("Melhor previsão:", forward(inputs, weights, biases))
if __name__ == "__main__":
    main()