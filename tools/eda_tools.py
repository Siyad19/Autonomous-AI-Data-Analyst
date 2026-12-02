
import pandas as pd
import numpy as np

from langchain_core.tools import tool
from sklearn.feature_selection import mutual_info_regression, mutual_info_classif
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor


def create_eda_tools(df):

    # -----------------------------------------
    # 1. DATASET PROFILE
    # -----------------------------------------

    @tool
    def get_dataset_overview():
        """Get dataset shape, columns, data types, missing values,
        duplicates and unique values."""

        return {
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": df.columns.tolist(),
            "data_types": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "duplicates": int(df.duplicated().sum()),
            "unique_values": df.nunique().to_dict()
        }

    # -----------------------------------------
    # 2. STATISTICAL ANALYSIS
    # -----------------------------------------

    @tool
    def get_statistical_summary(column: str):
        """Get mean, median, standard deviation, minimum,
        maximum and quartiles of a numerical column."""

        if column not in df.columns:
            return f"Column '{column}' not found."

        if not pd.api.types.is_numeric_dtype(df[column]):
            return f"Column '{column}' is not numerical."

        return df[column].describe().to_dict()

    @tool
    def get_skewness(column: str):
        """Calculate skewness to understand the distribution
        of a numerical feature."""

        if column not in df.columns:
            return f"Column '{column}' not found."

        if not pd.api.types.is_numeric_dtype(df[column]):
            return "Skewness requires a numerical column."

        return float(df[column].skew())

    # -----------------------------------------
    # 3. CORRELATION ANALYSIS
    # -----------------------------------------

    @tool
    def analyze_correlations():
        """Identify strong positive and negative correlations
        between numerical features."""

        numeric_df = df.select_dtypes(include=np.number)

        if numeric_df.shape[1] < 2:
            return "At least two numerical columns are required."

        corr = numeric_df.corr(method="pearson")

        results = []

        for i, col1 in enumerate(corr.columns):
            for col2 in corr.columns[i + 1:]:
                value = corr.loc[col1, col2]

                if pd.notna(value) and abs(value) >= 0.5:
                    results.append({
                        "feature_1": col1,
                        "feature_2": col2,
                        "correlation": round(float(value), 3),
                        "relationship": (
                            "Positive" if value > 0 else "Negative"
                        )
                    })

        return sorted(
            results,
            key=lambda x: abs(x["correlation"]),
            reverse=True
        )

    # -----------------------------------------
    # 4. FEATURE IMPORTANCE
    # -----------------------------------------

    @tool
    def analyze_feature_importance(
        target_column: str,
        task_type: str = "auto"
    ):
        """Identify important predictive features using
        Random Forest and Mutual Information.

        target_column: Target variable.
        task_type: auto, classification or regression.
        """

        if target_column not in df.columns:
            return f"Target column '{target_column}' not found."

        data = df.dropna(subset=[target_column]).copy()

        if data[target_column].nunique() < 2:
            return "Target must contain at least two unique values."

        if task_type not in ["auto", "classification", "regression"]:
            return "Invalid task type."

        y = data[target_column]

        if task_type == "auto":
            if (
                y.dtype == "object"
                or str(y.dtype) == "category"
                or y.dtype == "bool"
                or y.nunique() <= 10
            ):
                task_type = "classification"
            else:
                task_type = "regression"

        if task_type == "classification" and y.nunique() > 50:
            return "Too many target classes. Verify task type."

        X = data.drop(columns=[target_column])

        # Remove datetime and entirely empty columns.
        X = X.drop(
            columns=X.select_dtypes(
                include=["datetime", "datetimetz"]
            ).columns
        )

        X = X.dropna(axis=1, how="all")

        if X.empty:
            return "No usable predictor features found."

        # Encode categorical columns.
        X = pd.get_dummies(X, dummy_na=True)

        # Remove infinite values and impute missing values.
        X = X.replace([np.inf, -np.inf], np.nan)

        X = X.fillna(X.median())

        if X.empty:
            return "No usable features available."

        try:
            if task_type == "classification":
                if y.value_counts().min() < 2:
                    return "Each target class needs at least two samples."

                y_encoded = pd.factorize(y)[0]

                mi = mutual_info_classif(
                    X, y_encoded, random_state=42
                )

                model = RandomForestClassifier(
                    n_estimators=150,
                    random_state=42,
                    class_weight="balanced"
                )

            else:
                if not pd.api.types.is_numeric_dtype(y):
                    return "Regression requires a numerical target."

                mi = mutual_info_regression(
                    X, y, random_state=42
                )

                model = RandomForestRegressor(
                    n_estimators=150,
                    random_state=42
                )

            model.fit(X, y)

            # Aggregate encoded feature importance
            # back to original column names.
            importance = {}

            for encoded_col, score in zip(
                X.columns, model.feature_importances_
            ):
                original_col = next(
                    (
                        col for col in data.columns
                        if col != target_column
                        and (
                            encoded_col == col
                            or encoded_col.startswith(f"{col}_")
                        )
                    ),
                    encoded_col
                )

                importance[original_col] = (
                    importance.get(original_col, 0) + float(score)
                )

            mi_importance = {}

            for encoded_col, score in zip(X.columns, mi):
                original_col = next(
                    (
                        col for col in data.columns
                        if col != target_column
                        and (
                            encoded_col == col
                            or encoded_col.startswith(f"{col}_")
                        )
                    ),
                    encoded_col
                )

                mi_importance[original_col] = (
                    mi_importance.get(original_col, 0) + float(score)
                )

            return {
                "target": target_column,
                "task_type": task_type,
                "random_forest_importance": dict(
                    sorted(
                        importance.items(),
                        key=lambda x: x[1],
                        reverse=True
                    )
                ),
                "mutual_information": dict(
                    sorted(
                        mi_importance.items(),
                        key=lambda x: x[1],
                        reverse=True
                    )
                ),
                "warning": "Feature importance indicates predictive "
                           "usefulness, not causation."
            }

        except Exception as e:
            return f"Feature importance analysis failed: {str(e)}"

    # -----------------------------------------
    # 5. OUTLIER DETECTION
    # -----------------------------------------

    @tool
    def detect_outliers(column: str):
        """Detect numerical outliers using the IQR method."""

        if column not in df.columns:
            return f"Column '{column}' not found."

        if not pd.api.types.is_numeric_dtype(df[column]):
            return "Outlier detection requires a numerical column."

        series = df[column].dropna()

        if series.empty:
            return "No valid numerical observations."

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        outliers = series[
            (series < lower) | (series > upper)
        ]

        return {
            "column": column,
            "outlier_count": int(len(outliers)),
            "outlier_percentage": round(
                len(outliers) / len(series) * 100, 2
            ),
            "lower_bound": float(lower),
            "upper_bound": float(upper),
            "examples": outliers.head(10).tolist()
        }

    # -----------------------------------------
    # 6. CATEGORICAL ANALYSIS
    # -----------------------------------------

    @tool
    def analyze_categorical_column(column: str):
        """Analyze category frequency and percentage
        distribution of a categorical column."""

        if column not in df.columns:
            return f"Column '{column}' not found."

        if not (
            df[column].dtype == "object"
            or isinstance(df[column].dtype, pd.CategoricalDtype)
            or df[column].dtype == "bool"
        ):
            return "Please provide a categorical column."

        counts = df[column].value_counts(dropna=False)

        percentages = (
            df[column].value_counts(normalize=True, dropna=False) * 100
        )

        return {
            "column": column,
            "category_counts": counts.head(20).to_dict(),
            "category_percentages": percentages.head(20).round(2).to_dict()
        }

    # -----------------------------------------
    # RETURN ALL TOOLS
    # -----------------------------------------

    return [
        get_dataset_overview,
        get_statistical_summary,
        get_skewness,
        analyze_correlations,
        analyze_feature_importance,
        detect_outliers,
        analyze_categorical_column
    ]
