
import numpy as np
import math
import SimpleLinearRegression as slr

def calSigmoidValue(Z):
    # Formula of Mean Square Error
    # sigmoidValue = 1 / 1 + e ** z
    e = 2.718
    sigmoidvalue = 1 / (1 + (e ** Z))
    return sigmoidvalue

def main():
    line = "="*40

    X = [50, 30, 20, 40, 60]
    Y = [3, 4, 2, 4, 5]

    mean_X = slr.calMean(X)
    mean_Y = slr.calMean(Y)

    print(line)
    print("Mean of X : ", mean_X)
    print("Mean of Y : ", mean_Y)

    m = slr.calSlope_M(X, Y, mean_X, mean_Y)

    print(line)
    print("Slope (m) : ", m)

    C = slr.calIntercept_C(m, mean_X, mean_Y)

    print(line)
    print("Intercept (C) : ", C)    
    
    print(line)
    print("Predict all YP of X")

    YP = []

    for value in X:
        YP.append(slr.predict(value, 0.1, -4))

    for value in YP:
        print(value)

    print(line)
    print("flip all YP of value")

    for z in YP:
        print(-z)

    print(line)
    print("Sigmoid value")
    for z in YP:
        print(calSigmoidValue(-z))

    print(line)
    print("Prediction of X : ")
    for i in range(len(YP)):
        Ans = calSigmoidValue(-YP[i])
        if(Ans >= 0.5):
            print(f"Age (X) : {X[i]} ==> Result (Y) : {1}")
        else:
            print(f"Age (X) : {X[i]} ==> Result (Y) : {0}")

if(__name__ == "__main__"):
    main()