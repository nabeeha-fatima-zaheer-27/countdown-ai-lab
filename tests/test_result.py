import pytest
from engine.result import SearchResult

def test_error():
    r = SearchResult("BFS", 150, 150, "(25 * 6)", "EXACT", 10, 0.01)
    assert r.error == 0

def test_wrong_exact_rejected():
    with pytest.raises(ValueError):
        SearchResult("BFS", 150, 155, "155", "EXACT", 10, 0.01)