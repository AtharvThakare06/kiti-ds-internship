import numpy as np
import pandas as pd


def clean_titanic(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    data = data.drop_duplicates()

    data["Sex"] = data["Sex"].str.strip().str.lower()
    data["Embarked"] = data["Embarked"].str.strip().str.upper()

    raw_title = data["Name"].str.extract(r",\s*([^\.]+)\.", expand=False).str.strip()
    data["title"] = raw_title.replace({"Mlle": "Miss", "Ms": "Miss", "Mme": "Mrs"})
    keep_titles = ["Mr", "Mrs", "Miss", "Master"]
    data["title"] = data["title"].where(data["title"].isin(keep_titles), "Rare")

    title_medians = data.groupby("title")["Age"].transform("median")
    data["Age"] = data["Age"].fillna(title_medians).fillna(data["Age"].median())

    if not data["Embarked"].mode().empty:
        data["Embarked"] = data["Embarked"].fillna(data["Embarked"].mode()[0])

    data["has_cabin"] = data["Cabin"].notna().astype(int)
    data["deck"] = data["Cabin"].str.strip().str[0].fillna("Unknown")
    data = data.drop(columns=["Cabin"])

    data["fare_log"] = np.log1p(data["Fare"])
    data["family_size"] = data["SibSp"] + data["Parch"] + 1
    data["is_alone"] = (data["family_size"] == 1).astype(int)

    for col in ["Sex", "Embarked", "Pclass"]:
        data[col] = data[col].astype("category")

    return data


if __name__ == "__main__":
    raw = pd.read_csv("train.csv")
    cleaned = clean_titanic(raw)
    cleaned.to_csv("titanic_clean.csv", index=False)
    print("Saved titanic_clean.csv:", cleaned.shape)
