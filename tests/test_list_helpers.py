import pytest

from list_helpers import batch_count, chunk, percent_done


def test_chunk_even_split():
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_chunk_rejects_non_positive_size():
    with pytest.raises(ValueError):
        chunk([1, 2], 0)


def test_percent_done():
    assert percent_done(1, 4) == 25
    assert percent_done(3, 3) == 100


def test_percent_done_empty_workload():
    assert percent_done(0, 0) == 100


def test_batch_count():
    assert batch_count(4, 2) == 2
