"""Main orchestration script for Decision Tree vs. KNN benchmarking.

Runs a warm-up pass followed by 3x10-fold Repeated Stratified Cross-Validation
(30 paired runs), records inference latency in milliseconds with GC disabled
and classification accuracy in percent, exports results to CSV, and logs
hardware/software environment specifications to Markdown.
"""

from datetime import datetime
import gc
import json
from pathlib import Path
import platform
import time
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import psutil
import sklearn
from sklearn.metrics import accuracy_score
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.pipeline import Pipeline

from models import get_models
from preprocessing import load_and_validate_data

PROJECT_ROOT = Path(__file__).resolve().parent
CONFIG_PATH = PROJECT_ROOT / "experiment_configuration.json"


def load_config(config_path: Path = CONFIG_PATH) -> Dict[str, Any]:
    """Load experiment configuration from a JSON file.

    Args:
        config_path: Path to ``experiment_configuration.json``.

    Returns:
        Parsed configuration dictionary.
    """
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def resolve_output_path(path_str: str) -> Path:
    """Resolve an output path relative to the project root if not absolute."""
    path = Path(path_str)
    if path.is_absolute():
        return path
    return PROJECT_ROOT / path


def run_warmup(
    X: pd.DataFrame,
    y: pd.Series,
    cv: RepeatedStratifiedKFold,
    config: Dict[str, Any],
) -> None:
    """Execute one unlogged fit-and-predict pass to stabilize caches.

    Args:
        X: Feature matrix.
        y: Target vector.
        cv: Configured cross-validation splitter.
        config: Experiment configuration dictionary.
    """
    train_idx, test_idx = next(cv.split(X, y))
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train = y.iloc[train_idx]

    # [PENANDA WARM-UP ALGORITMA: Decision Tree & K-Nearest Neighbors (KNN)]
    # Menjalankan 1 kali training dan prediksi awal di luar loop utama agar
    # cache CPU dan inisialisasi library untuk kedua algoritma stabil.
    warmup_models = get_models(config)
    for model in warmup_models.values():
        model.fit(X_train, y_train)
        _ = model.predict(X_test)


def measure_inference_time_ms(
    model: Pipeline,
    X_test: pd.DataFrame,
    repeats: int,
) -> Tuple[float, np.ndarray]:
    """Measure mean inference latency in milliseconds with GC disabled.

    Args:
        model: Fitted scikit-learn ``Pipeline``.
        X_test: Test feature subset for prediction.
        repeats: Number of repeated ``.predict()`` calls to average.

    Returns:
        Tuple ``(mean_latency_ms, y_pred)`` where ``mean_latency_ms`` is the
        mean inference time per ``.predict()`` call in milliseconds and
        ``y_pred`` is the predicted class array.
    """
    if repeats < 1:
        raise ValueError("inference_repeats_per_fold must be at least 1.")

    y_pred: Optional[np.ndarray] = None
    gc.disable()
    try:
        start_time = time.perf_counter()
        for _ in range(repeats):
            y_pred = model.predict(X_test)
        elapsed_seconds = time.perf_counter() - start_time
    finally:
        gc.enable()

    assert y_pred is not None
    mean_latency_ms = (elapsed_seconds / repeats) * 1000.0
    return mean_latency_ms, y_pred


def run_benchmark(
    X: pd.DataFrame,
    y: pd.Series,
    config: Dict[str, Any],
) -> pd.DataFrame:
    """Execute the paired 3x10-fold CV benchmark for Decision Tree and KNN.

    Args:
        X: Validated 31-feature DataFrame.
        y: Validated 3-class target Series.
        config: Experiment configuration dictionary.

    Returns:
        DataFrame with 30 rows containing ``Run_ID``, ``Repeat``, ``Fold``,
        ``DT_Inference_ms``, ``KNN_Inference_ms``, ``DT_Accuracy_pct``,
        and ``KNN_Accuracy_pct``.
    """
    n_splits = int(config["cv_n_splits"])
    n_repeats = int(config["cv_n_repeats"])
    random_state = int(config["random_state"])
    inference_repeats = int(config["inference_repeats_per_fold"])

    # [PENANDA ALGORITMA VALIDASI: RepeatedStratifiedKFold]
    # Membagi dataset secara terstratifikasi (proporsi 3 kelas target seimbang)
    # sebanyak 3 pengulangan x 10 fold = 30 putaran berpasangan.
    cv = RepeatedStratifiedKFold(
        n_splits=n_splits,
        n_repeats=n_repeats,
        random_state=random_state,
    )

    print("Running warm-up pass...")
    run_warmup(X, y, cv, config)

    total_runs = n_splits * n_repeats
    print(f"Starting paired benchmark ({n_repeats}x{n_splits} = {total_runs} runs)...")

    results: List[Dict[str, Any]] = []
    for idx, (train_idx, test_idx) in enumerate(cv.split(X, y)):
        run_id = idx + 1
        repeat_num = (idx // n_splits) + 1
        fold_num = (idx % n_splits) + 1

        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

        # Inisialisasi pipeline baru untuk kedua algoritma pada fold ini
        fold_models = get_models(config)
        dt_model = fold_models["DecisionTree"]  # Pipeline algoritma Decision Tree
        knn_model = fold_models["KNN"]          # Pipeline algoritma K-Nearest Neighbors (KNN)

        # [PENANDA TRAINING ALGORITMA]
        # Latih algoritma Decision Tree dan KNN pada split train yang identik (berpasangan)
        dt_model.fit(X_train, y_train)   # Training algoritma Decision Tree
        knn_model.fit(X_train, y_train)  # Training algoritma K-Nearest Neighbors (KNN)

        # [PENANDA INFERENSI ALGORITMA]
        # Ukur waktu inferensi (ms) masing-masing algoritma pada data uji yang sama
        dt_inf_ms, dt_pred = measure_inference_time_ms(
            dt_model, X_test, inference_repeats
        )   # Inferensi algoritma Decision Tree
        knn_inf_ms, knn_pred = measure_inference_time_ms(
            knn_model, X_test, inference_repeats
        )   # Inferensi algoritma K-Nearest Neighbors (KNN)

        # [PENANDA EVALUASI AKURASI ALGORITMA]
        # Hitung akurasi klasifikasi (%) masing-masing algoritma
        dt_acc_pct = accuracy_score(y_test, dt_pred) * 100.0   # Akurasi Decision Tree (%)
        knn_acc_pct = accuracy_score(y_test, knn_pred) * 100.0  # Akurasi KNN (%)

        results.append(
            {
                "Run_ID": run_id,
                "Repeat": repeat_num,
                "Fold": fold_num,
                "DT_Inference_ms": dt_inf_ms,
                "KNN_Inference_ms": knn_inf_ms,
                "DT_Accuracy_pct": dt_acc_pct,
                "KNN_Accuracy_pct": knn_acc_pct,
            }
        )

        print(
            f"Run {run_id:02d}/{total_runs} (Repeat {repeat_num}, Fold {fold_num:02d}) | "
            f"DT: {dt_inf_ms:.4f} ms ({dt_acc_pct:.2f}%) | "
            f"KNN: {knn_inf_ms:.4f} ms ({knn_acc_pct:.2f}%)"
        )

    columns = [
        "Run_ID",
        "Repeat",
        "Fold",
        "DT_Inference_ms",
        "KNN_Inference_ms",
        "DT_Accuracy_pct",
        "KNN_Accuracy_pct",
    ]
    return pd.DataFrame(results, columns=columns)


def _get_cpu_model_name() -> str:
    """Retrieve a descriptive CPU model string, with Windows registry support."""
    if platform.system() == "Windows":
        try:
            import winreg  # Standard library on Windows

            key_path = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                cpu_name, _ = winreg.QueryValueEx(key, "ProcessorNameString")
                if isinstance(cpu_name, str) and cpu_name.strip():
                    return cpu_name.strip()
        except OSError:
            pass

    proc = platform.processor().strip()
    return proc if proc else platform.machine()


def record_hardware_software_specs(
    config: Dict[str, Any],
    output_path: Optional[Path] = None,
) -> Path:
    """Collect hardware/software environment details and write to Markdown.

    Args:
        config: Experiment configuration dictionary.
        output_path: Optional target Markdown file path. Defaults to
            ``specs_output_md`` in ``config`` or ``hardware_software_specs.md``.

    Returns:
        Path to the written Markdown file.
    """
    target_path = output_path or resolve_output_path(
        config.get("specs_output_md", "hardware_software_specs.md")
    )

    timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)")
    os_info = f"{platform.system()} {platform.release()} ({platform.version()})"
    arch_info = platform.machine()
    cpu_name = _get_cpu_model_name()
    physical_cores = psutil.cpu_count(logical=False)
    logical_threads = psutil.cpu_count(logical=True)
    cpu_freq = psutil.cpu_freq()
    freq_str = (
        f"{cpu_freq.current:.0f} MHz (Max: {cpu_freq.max:.0f} MHz)"
        if cpu_freq is not None
        else "N/A"
    )
    ram_total_gb = psutil.virtual_memory().total / (1024 ** 3)

    content = (
        "# Spesifikasi Hardware & Software Eksperimen\n\n"
        "> File ini diperbarui secara otomatis oleh `benchmark.py` setiap kali eksperimen selesai dijalankan.\n\n"
        f"**Timestamp Eksekusi:** `{timestamp}`\n\n"
        "## 1. Spesifikasi Hardware\n\n"
        "| Komponen | Detail |\n"
        "| :--- | :--- |\n"
        f"| **Sistem Operasi** | {os_info} |\n"
        f"| **Arsitektur** | {arch_info} |\n"
        f"| **Prosesor (CPU)** | {cpu_name} |\n"
        f"| **Physical Cores / Logical Threads** | {physical_cores} Cores / {logical_threads} Threads |\n"
        f"| **Frekuensi CPU (Saat Eksekusi)** | {freq_str} |\n"
        f"| **Total RAM** | {ram_total_gb:.2f} GB |\n\n"
        "## 2. Spesifikasi Software & Library\n\n"
        "| Komponen | Versi |\n"
        "| :--- | :--- |\n"
        f"| **Python** | {platform.python_version()} ({platform.python_implementation()}) |\n"
        f"| **scikit-learn** | {sklearn.__version__} |\n"
        f"| **pandas** | {pd.__version__} |\n"
        f"| **numpy** | {np.__version__} |\n"
        f"| **psutil** | {psutil.__version__} |\n\n"
        "## 3. Ringkasan Konfigurasi Eksekusi\n\n"
        "| Parameter | Nilai |\n"
        "| :--- | :--- |\n"
        f"| **Dataset** | `{config['dataset_path']}` |\n"
        f"| **Cross-Validation** | {config['cv_n_repeats']}x{config['cv_n_splits']}-fold RepeatedStratifiedKFold (`random_state={config['random_state']}`) |\n"
        f"| **Inference Repeats / Fold** | {config['inference_repeats_per_fold']} |\n"
        f"| **DecisionTree Params** | `{json.dumps(config['dt_params'])}` |\n"
        f"| **KNN Params** | `{json.dumps(config['knn_params'])}` |\n"
        f"| **Output CSV** | `{config['output_csv']}` |\n"
    )

    target_path.write_text(content, encoding="utf-8")
    return target_path


def main() -> None:
    """Entry point for running the complete benchmarking pipeline."""
    config = load_config()
    X, y = load_and_validate_data(config)
    print(
        f"Dataset validated: {X.shape[0]} rows, {X.shape[1]} features, "
        f"{y.nunique()} target classes."
    )

    results_df = run_benchmark(X, y, config)

    output_csv_path = resolve_output_path(config["output_csv"])
    results_df.to_csv(output_csv_path, sep=",", decimal=".", index=False)
    print(f"Benchmark results saved to: {output_csv_path}")

    specs_path = record_hardware_software_specs(config)
    print(f"Hardware/software specs recorded to: {specs_path}")


if __name__ == "__main__":
    main()
