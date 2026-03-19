
import numpy as np
import math

def EculideanDistance(P1, P2):
    return math.sqrt((P2['X'] - P1['X']) ** 2 + (P2['Y'] - P1['Y']) ** 2)


def main():

    # K-Nearest Neighbours formula Eculidean distance
    # Distance = sqrt((X2 - X1) ** 2 + (Y2 - Y1)) ** 2

    line = "="*40
    data = [
        {'point': 'A', 'X': 1, 'Y': 2, 'label': 'Red'},
        {'point': 'B', 'X': 2, 'Y': 3, 'label': 'Red'},
        {'point': 'C', 'X': 3, 'Y': 1, 'label': 'Blue'},
        {'point': 'D', 'X': 4, 'Y': 5, 'label': 'Blue'},
    ]

    print(line)
    print("Training Data set : ")

    for i in data:
        print(i)

    new_point = {'X': 3, 'Y': 3}

    print(line)
    print("Claculate distance : ")

    for value in data:
        value['Distance'] = EculideanDistance(value, new_point)

    for value in data:
        print(value)

    sorted_data = sorted(data, key=lambda item : item['Distance'])

    print(line)
    print("Sorted data by distance : ")

    for value in sorted_data:
        print(value)


    K = 3
    K_Nearest = sorted_data[:K]
    print(line)
    print("K_Nearest : 3")
    for value in K_Nearest:
        print(value)

    print(line)
    print("Majority Voting : ")
    
    Red = 0
    Blue = 0

    for value in K_Nearest:
        if(value['label'] == 'Red'):
            Red = Red + 1
        else:
            Blue = Blue + 1

    print("Blue majority is : ", Blue)
    print("Red mejority is : ", Red)

    if(Red > Blue):
        print("Prediction is : Red")
    else:
        print("Prediction is : Blue")

if(__name__ == "__main__"):
    main()