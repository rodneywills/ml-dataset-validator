import pandas as pd
import sys

def validate_dataset(file):
    df = pd.read_csv(file)

    print("Dataset shape:", df.shape)

    print("\nColumns:")
    for col in df.columns:
        print("-", col)

    print("\nMissing values per column:")
    print(df.isnull().sum())

    if df.isnull().sum().sum() == 0:
        print("\nDataset looks clean.")
    else:
        print("\nDataset contains missing values.")

if __name__ == "__main__":
    validate_dataset(sys.argv[1])
