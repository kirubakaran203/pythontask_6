from abc import ABC, abstractmethod

class Model(ABC):
    @abstractmethod
    def predict(self, data):
        pass


class LinearModel(Model):
    def predict(self, data):
        return "Linear Model Prediction"


class TreeModel(Model):
    def predict(self, data):
        return "Tree Model Prediction"


model_type = input("Enter model (linear/tree): ").lower()

if model_type == "linear":
    model = LinearModel()
elif model_type == "tree":
    model = TreeModel()
else:
    print("Invalid model")
    exit()

data = input("Enter data: ")
print(model.predict(data))
