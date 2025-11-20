import pytest
from tasks import rectangle_areas, generate_music_lists, find_common_even


class TestTasks:
    def test_rectangle_areas(self):
        gen = rectangle_areas()
        areas = [next(gen) for _ in range(100)]
        assert len(areas) == 100
        assert all(isinstance(area, int) for area in areas)

    def test_generate_music_lists(self):
        n, a, b = 10, 5, 7
        matrix = generate_music_lists(n, a, b)
        assert len(matrix) == n
        assert all(a <= len(row) <= b for row in matrix)

    def test_find_common_even(self):
        list1 = [1, 2, 3, 4, 5]
        list2 = [4, 5, 6, 7, 8]
        result = find_common_even(list1, list2)
        assert result == [4]

    def test_find_common_even_empty(self):
        list1 = [1, 3, 5]
        list2 = [2, 4, 6]
        result = find_common_even(list1, list2)
        assert result == []
