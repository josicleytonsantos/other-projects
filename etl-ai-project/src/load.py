import pandas as pd

def save_data(users, path):
    df = pd.DataFrame(users)
    df.to_csv(path, index=False)