import pytest
from euclid import euclidiana

# Sample data for testing
# This should ideally mimic the structure of 'basepeople' or 'baseitem'
# that would be loaded by loaddb.py
sample_base = {
    'User1': {'ItemA': 4, 'ItemB': 3, 'ItemC': 5},
    'User2': {'ItemA': 5, 'ItemB': 4, 'ItemC': 2},
    'User3': {'ItemA': 2, 'ItemB': 5, 'ItemC': 4},
}

def test_euclidiana_same_user():
    # A user should have perfect similarity with themselves
    assert euclidiana(sample_base, 'User1', 'User1') == 1.0

def test_euclidiana_different_users():
    # Test with two different users
    # Expected value needs to be calculated manually for verification
    # For User1 (4,3,5) and User2 (5,4,2)
    # (4-5)^2 + (3-4)^2 + (5-2)^2 = (-1)^2 + (-1)^2 + (3)^2 = 1 + 1 + 9 = 11
    # Similarity = 1 / (1 + sqrt(11)) approx 1 / (1 + 3.3166) = 1 / 4.3166 approx 0.2316
    expected_similarity = 1 / (1 + ( (4-5)**2 + (3-4)**2 + (5-2)**2 )**0.5 )
    assert euclidiana(sample_base, 'User1', 'User2') == pytest.approx(expected_similarity)

def test_euclidiana_no_common_items():
    # Add a user with no common items
    sample_base_no_common = {
        'User1': {'ItemA': 4, 'ItemB': 3},
        'User4': {'ItemD': 1, 'ItemE': 2},
    }
    # If no common items, similarity should be 0
    assert euclidiana(sample_base_no_common, 'User1', 'User4') == 0

def test_euclidiana_one_common_item():
    # Test with only one common item
    sample_base_one_common = {
        'User1': {'ItemA': 4, 'ItemB': 3},
        'User5': {'ItemA': 5, 'ItemF': 2},
    }
    # (4-5)^2 = 1
    # Similarity = 1 / (1 + sqrt(1)) = 1 / 2 = 0.5
    assert euclidiana(sample_base_one_common, 'User1', 'User5') == 0.5
