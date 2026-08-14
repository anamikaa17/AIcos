import pandas as pd
from sklearn.tree import DecisionTreeClassifier

class AISelector:

    def __init__(self):

        data = pd.read_csv("data/consensus_data.csv")

        X = data[
            ['latency',
             'load',
             'trust',
             'fault',
             'cpu']
        ]

        y = data['consensus']

        self.model = DecisionTreeClassifier()

        self.model.fit(X,y)

    def choose(self, metrics):

        sample = [[
            metrics["latency"],
            metrics["load"],
            metrics["trust"],
            metrics["fault"],
            metrics["cpu"]
        ]]

        return self.model.predict(sample)[0]