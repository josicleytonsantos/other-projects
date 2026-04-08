import pandas as pd

def extract_data(path):
    df = pd.read_csv(path)
    return df.to_dict(orient='records')