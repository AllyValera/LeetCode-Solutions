# Example file for testing
import pytest

from grind_75.two_sum import Solution

@pytest.fixture
def solution():
    return Solution()

def test_basic_case(solution):
    assert solution.twoSum([2, 7, 11, 15], 9) == [0, 1]

def test_numbers_not_at_start(solution):
    assert solution.twoSum([3, 2, 4], 6) == [1, 2]

def test_duplicate_numbers(solution):
    assert solution.twoSum([3, 3], 6) == [0, 1]

# python3 -m pytest tests/two_sum_test.py -v