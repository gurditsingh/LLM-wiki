import math

import pytest

from llm_wiki_embeddings.similarity import cosine_similarity


def test_cosine_similarity_returns_one_for_same_direction():
    assert cosine_similarity([1.0, 2.0, 3.0], [1.0, 2.0, 3.0]) == pytest.approx(1.0)


def test_cosine_similarity_returns_zero_for_orthogonal_vectors():
    assert cosine_similarity([1.0, 0.0], [0.0, 1.0]) == pytest.approx(0.0)


def test_cosine_similarity_returns_negative_for_opposite_vectors():
    assert cosine_similarity([1.0, 0.0], [-1.0, 0.0]) == pytest.approx(-1.0)


def test_cosine_similarity_rejects_empty_vectors():
    with pytest.raises(ValueError, match="Vectors must not be empty"):
        cosine_similarity([], [])


def test_cosine_similarity_rejects_mismatched_dimensions():
    with pytest.raises(ValueError, match="same dimensions"):
        cosine_similarity([1.0, 2.0], [1.0])


def test_cosine_similarity_rejects_zero_magnitude_vectors():
    with pytest.raises(ValueError, match="zero magnitude"):
        cosine_similarity([0.0, 0.0], [1.0, 2.0])


def test_cosine_similarity_rejects_non_finite_values():
    with pytest.raises(ValueError, match="finite numbers"):
        cosine_similarity([1.0, math.nan], [1.0, 2.0])
