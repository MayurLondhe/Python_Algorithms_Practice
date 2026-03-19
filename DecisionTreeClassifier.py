
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

def main():
    # Fetures : [Weight, Surface] Surface: Rough = 1, Smooth = 0

    X = [
        [35, 1], [40, 1], [55, 1], [65, 1], [70, 1],
        [92, 0], [95, 0], [100, 0], [105, 0], [110, 0]
    ]

    # Label: Tennis = 1, Cricket = 0

    Y = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]

    # Model
    model = DecisionTreeClassifier(criterion="gini", random_state=42)
    model.fit(X, Y)

    # Test sample
    test_ball = [85, 0] # weight = 85, smooth
    Y_pred = model.predict([test_ball])[0]

    if(Y_pred == 1):
        print("Prediction : Tennis")
    else:
        print("Prediction : Cricket")

    plt.figure(figsize=(7, 5))
    plot_tree(model, feature_names=["Weight", "Surface"], class_names=["Tennis", "Cricket"], filled=True)

    plt.show()

if(__name__ == "__main__"):
    main()