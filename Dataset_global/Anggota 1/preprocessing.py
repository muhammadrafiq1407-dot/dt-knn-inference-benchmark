"""Data loading and validation module for the benchmarking experiment."""

from pathlib import Path
from typing import Any, Dict, Tuple

import pandas as pd


def _resolve_dataset_path(dataset_path: str) -> Path:
    """Resolve the dataset path relative to CWD or the project root directory."""
    path = Path(dataset_path)
    if path.is_absolute() or path.exists():
        return path
    return Path(__file__).resolve().parent / path


def load_and_validate_data(
    config: Dict[str, Any],
) -> Tuple[pd.DataFrame, pd.Series]:
    """Load the healthcare dataset and run structural integrity assertions.

    Args:
        config: Dictionary loaded from ``experiment_configuration.json``.

    Returns:
        Tuple ``(X, y)`` where ``X`` contains the 31 numeric feature columns
        and ``y`` contains the ``Test_Results_Target`` series.

    Raises:
        FileNotFoundError: If the dataset CSV file cannot be found.
        AssertionError: If row count, column count, missing values, or
            numeric data type checks fail.
    """
    csv_path = _resolve_dataset_path(config["dataset_path"])
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {csv_path}")

    df = pd.read_csv(
        csv_path,
        sep=config["csv_sep"],
        decimal=config["csv_decimal"],
        encoding=config["csv_encoding"],
    )

    target_column = config["target_column"]

    assert len(df) == 3000, f"Expected 3000 rows, got {len(df)}."
    assert df.shape[1] == 32, f"Expected 32 columns, got {df.shape[1]}."
    assert int(df.isna().sum().sum()) == 0, "Dataset contains missing values."
    assert all(
        pd.api.types.is_numeric_dtype(df[col]) for col in df.columns
    ), "All dataset columns must be numeric."
    assert (
        target_column in df.columns
    ), f"Target column '{target_column}' not found in dataset."

    X = df.drop(columns=[target_column])
    y = df[target_column]

    assert X.shape[1] == 31, f"Expected 31 feature columns, got {X.shape[1]}."
    return X, y
