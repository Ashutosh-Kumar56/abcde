import pandas as pd
print("Loading train.csv...")
train = pd.read_csv("train.csv", encoding='latin1', nrows=5)
print("Train columns:", train.columns)
print("Train head:\n", train)

print("\nLoading test.csv...")
test = pd.read_csv("test.csv", encoding='latin1', nrows=5)
print("Test columns:", test.columns)
print("Test head:\n", test)
