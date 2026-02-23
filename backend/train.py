"""Train a regression model for Navi Mumbai house prices.

This script reads `navi_mumbai_real_estate_uncleaned_2500.csv` from the
repository root, performs simple preprocessing, trains a RandomForestRegressor,
and writes the fitted pipeline to `backend/models/model.pkl`.

Run: python backend/train.py
"""
from pathlib import Path
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from joblib import dump


ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "navi_mumbai_real_estate_uncleaned_2500.csv"
OUT_DIR = Path(__file__).resolve().parents[0] / "models"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def load_data(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    return df


def build_pipeline(df: pd.DataFrame) -> Pipeline:
    # Heuristic: pick numeric and categorical columns
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    # exclude target if present
    target = None
    if "price" in numeric_cols:
        numeric_cols.remove("price")
        target = "price"

    # fallback: try common column names
    if target is None:
        for t in ("Price", "price_inr", "house_price"):
            if t in df.columns:
                target = t
                break

    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

    numeric_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="constant", fill_value="missing")),
        ("ohe", OneHotEncoder(handle_unknown="ignore", sparse=False)),
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_cols),
            ("cat", categorical_transformer, cat_cols),
        ]
    )

    model = RandomForestRegressor(n_estimators=100, random_state=42)

    pipeline = Pipeline([("preprocessor", preprocessor), ("model", model)])
    return pipeline, target, numeric_cols, cat_cols


def main() -> None:
    df = load_data(CSV)
    pipeline, target, num_cols, cat_cols = build_pipeline(df)

    if target is None:
        raise RuntimeError("Target column not found. Please ensure a 'price' column exists.")

    X = df[num_cols + cat_cols]
    y = df[target]

    print("Training model...")
    pipeline.fit(X, y)

    model_path = OUT_DIR / "model.pkl"
    dump(pipeline, model_path)
    print(f"Saved trained pipeline to {model_path}")


if __name__ == "__main__":
    main()
