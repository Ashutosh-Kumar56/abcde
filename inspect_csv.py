import pandas as pd
print("Loading data...")
try:
    train = pd.read_csv("train.csv", encoding='latin1')
    print("Train shape:", train.shape)
    print("Train head:\n", train.head(3))
except Exception as e:
    print("Error loading train.csv:", e)

try:
    test = pd.read_csv("test.csv", encoding='latin1')
    print("Test shape:", test.shape)
    print("Test head:\n", test.head(3))
except Exception as e:
    print("Error loading test.csv:", e)
