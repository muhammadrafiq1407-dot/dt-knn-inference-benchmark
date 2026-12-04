"""Model pipeline factory for Decision Tree vs. KNN benchmarking."""

from typing import Any, Dict

# ==============================================================================
# PENANDA IMPORT ALGORITMA MACHINE LEARNING (TOPIK 09: DECISION TREE vs KNN)
# Dari pilihan K-Nearest Neighbors, Decision Tree, atau Random Forest,
# proyek ini menggunakan:
#   1. Decision Tree (DecisionTreeClassifier)
#   2. K-Nearest Neighbors / KNN (KNeighborsClassifier)
# (Random Forest tidak digunakan pada eksperimen perbandingan ini)
# ==============================================================================
from sklearn.neighbors import KNeighborsClassifier  # Algoritma K-Nearest Neighbors (KNN)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler  # Algoritma penskalaan fitur (Z-score)
from sklearn.tree import DecisionTreeClassifier  # Algoritma Decision Tree


def get_models(config: Dict[str, Any]) -> Dict[str, Pipeline]:
    """Build unfitted scikit-learn pipelines for Decision Tree and KNN.

    Each pipeline wraps ``StandardScaler`` inside ``Pipeline`` so feature
    scaling is fitted exclusively on each fold's training split, preventing
    data leakage and ensuring consistent distance scaling for KNN.

    Args:
        config: Dictionary loaded from ``experiment_configuration.json``.

    Returns:
        Dictionary mapping model names (``"DecisionTree"`` and ``"KNN"``)
        to configured ``sklearn.pipeline.Pipeline`` instances.
    """
    dt_params = dict(config.get("dt_params", {}))
    knn_params = dict(config.get("knn_params", {}))

    return {
        # ----------------------------------------------------------------------
        # [PENANDA ALGORITMA 1: DECISION TREE]
        # Kode ini menggunakan algoritma Decision Tree (DecisionTreeClassifier).
        # Karakteristik: Eager learner berbasis aturan (pohon keputusan).
        # Saat .fit(), model membangun pohon keputusan; saat .predict(),
        # prediksi menelusuri cabang pohon sehingga inferensi sangat cepat.
        # ----------------------------------------------------------------------
        "DecisionTree": Pipeline(
            [
                # Penskalaan StandardScaler di dalam Pipeline agar dipelajari
                # hanya dari data latih tiap fold (mencegah data leakage).
                ("scaler", StandardScaler()),
                ("clf", DecisionTreeClassifier(**dt_params)),
            ]
        ),
        # ----------------------------------------------------------------------
        # [PENANDA ALGORITMA 2: K-NEAREST NEIGHBORS (KNN)]
        # Kode ini menggunakan algoritma K-Nearest Neighbors (KNeighborsClassifier).
        # Karakteristik: Lazy learner berbasis jarak antar-tetangga terdekat.
        # Tidak membentuk model eksplisit saat .fit(), melainkan menghitung jarak
        # ke seluruh data latih saat .predict(), sehingga sangat bergantung pada
        # StandardScaler dan memiliki waktu inferensi lebih lambat.
        # ----------------------------------------------------------------------
        "KNN": Pipeline(
            [
                # StandardScaler wajib untuk algoritma KNN agar fitur bernilai
                # besar (mis. Billing Amount) tidak mendominasi jarak Euclidean.
                ("scaler", StandardScaler()),
                ("clf", KNeighborsClassifier(**knn_params)),
            ]
        ),
    }
