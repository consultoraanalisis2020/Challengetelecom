
import pandas as pd

def load_data(path_or_url: str) -> pd.DataFrame:
    return pd.read_json(path_or_url)

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.drop_duplicates()
    if "TotalCharges" in df.columns:
        df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.dropna(how="all")
    return df

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if "MonthlyCharges" in df.columns:
        df["Cuentas_Diarias"] = df["MonthlyCharges"] / 30
    for col in df.select_dtypes(include="object").columns:
        if set(df[col].dropna().unique()) <= {"Yes","No","Sí","No","si","no"}:
            df[col] = df[col].str.lower().map({"yes":1,"sí":1,"si":1,"no":0})
    return df
