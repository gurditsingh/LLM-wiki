from __future__ import annotations

import math
from collections.abc import Sequence


def cosine_similarity(left: Sequence[float], right: Sequence[float]) -> float:
    _validate_vector_pair(left, right)

    dot_product = sum(a * b for a, b in zip(left, right))
    left_magnitude = math.sqrt(sum(value * value for value in left))
    right_magnitude = math.sqrt(sum(value * value for value in right))

    if left_magnitude == 0.0 or right_magnitude == 0.0:
        raise ValueError("Vectors must not have zero magnitude")

    return dot_product / (left_magnitude * right_magnitude)


def _validate_vector_pair(left: Sequence[float], right: Sequence[float]) -> None:
    if not left or not right:
        raise ValueError("Vectors must not be empty")

    if len(left) != len(right):
        raise ValueError("Vectors must have the same dimensions")

    for value in [*left, *right]:
        if not isinstance(value, int | float) or not math.isfinite(value):
            raise ValueError("Vectors must contain finite numbers")
