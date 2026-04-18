from sklearn.ensemble import RandomForestClassifier
import numpy as np

class DoSModel:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100)

    def train(self):
        # Dummy training data
        X = np.array([
            [100, 4.5],
            [200, 2.0],
            [150, 3.5],
            [300, 1.2]
        ])
        y = ["Normal", "DoS", "Flash", "DoS"]

        self.model.fit(X, y)

    def predict(self, packet_count, entropy):
        return self.model.predict([[packet_count, entropy]])[0]