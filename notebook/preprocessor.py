from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from category_encoders import OneHotEncoder
def preprocessor(num_col,cat_col):
    numeric_pipeline=Pipeline([
    ("impute",SimpleImputer(strategy="median")),
    ("scaler",StandardScaler()),

    ])
    categorical_pipeline=Pipeline([
        ("impute",SimpleImputer(strategy="most_frequent")),
        ("encoder",OneHotEncoder(use_cat_names=True)),

    ])
    preprocessor=ColumnTransformer([
        ("num",numeric_pipeline,num_col),
        ("cat",categorical_pipeline,cat_col)
    ])
    return  preprocessor
