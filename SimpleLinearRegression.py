
import numpy as np
import math

def calMean(arr):
    n = len(arr)
    sum = 0
    for value in arr:
        sum = sum + value

    return sum / n

def calSlope_M(X, Y, mean_X, mean_Y):

    # Formula of slope m
    # m = sum(X - mean_X)(Y - mean_Y) / (X - mean_X) **2

    n = len(X)
    sum_x_X_mean_x = 0.0
    sum_x_mean_X_sqr = 0.0

    for i in range(n):
        sum_x_X_mean_x = sum_x_X_mean_x + ((X[i] - mean_X) * (Y[i] - mean_Y))
        sum_x_mean_X_sqr = sum_x_mean_X_sqr + ((X[i] - mean_X) ** 2)

    m = 0.0

    m = sum_x_X_mean_x / sum_x_mean_X_sqr

    return m

def calIntercept_C(m, mean_X, mean_Y):
    # Formula of Intercept C
    # mean_Y = m * mean_X + C

    C = 0.0

    C = mean_Y - m * mean_X

    return C

def predict(X, m, C):
    # Formula of YP (Regression equation)
    # YP = m X + C
    predictedValue = 0.0

    predictedValue = m * X + C

    return predictedValue

def calR2_Score(YP, mean_Y, Y):
    # Formula of R2_Score
    # R2_Score = sum(YP - mean_Y) ** 2/ sum(Y - mean_Y) ** 2

    R2_Score = 0.0

    n = len(Y)
    sum_YP_mean_Y_sqr = 0.0
    sum_Y_mean_Y = 0.0
    for i in range(n):
        sum_YP_mean_Y_sqr = sum_YP_mean_Y_sqr + ((YP[i] - mean_Y) ** 2)
        sum_Y_mean_Y = sum_Y_mean_Y + ((Y[i] - mean_Y) ** 2)

    R2_Score = sum_YP_mean_Y_sqr / sum_Y_mean_Y

    return R2_Score

def calMeanSquareError(Y, YP):
    # Formula of Mean Square Error
    # MSE = sum(Y - YP) / n

    n = len(Y)

    sum_Y_YP = 0.0
    for i in range(n):
        sum_Y_YP = sum_Y_YP + ((Y[i] - YP[i]) ** 2)

    MSE = sum_Y_YP / n
    
    return MSE

def main():
    line = "="*40

    X = [1, 2, 3, 4, 5]
    Y = [3, 4, 2, 4, 5]

    mean_X = calMean(X)
    mean_Y = calMean(Y)

    print(line)
    print("Mean of X : ", mean_X)
    print("Mean of Y : ", mean_Y)

    m = calSlope_M(X, Y, mean_X, mean_Y)

    print(line)
    print("Slope (m) : ", m)

    C = calIntercept_C(m, mean_X, mean_Y)

    print(line)
    print("Intercept (C) : ", C)    

    print(line)
    new_X = float(input("Enter X value for predict Y : "))

    Y_pred = predict(new_X, m, C)

    print(f"Predicted Y for X = {new_X} : {Y_pred}")


    print(line)
    print("Predict all YP of X")

    YP = []

    for value in X:
        YP.append(predict(value, m, C))

    for value in YP:
        print(value)

    print(line)
    R2_Score = calR2_Score(YP, mean_Y, Y)
    print("R2 Score is : ", R2_Score)

    print(line)
    MSE = calMeanSquareError(Y, YP)
    print("Mean Square Error is : ", MSE)


if(__name__ == "__main__"):
    main()