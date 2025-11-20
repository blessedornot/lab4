import random


def rectangle_areas():
    for length in range(200, 10001):
        for width in range(500, 100001):
            yield length * width


def generate_music_lists(n, a, b):
    p = ["до", "ре", "ми", "фа", "соль", "ля", "си"]
    return [[random.choice(p) for _ in range(random.randint(a, b))] for _ in range(n)]


def find_common_even(list1, list2):
    set1, set2 = set(list1), set(list2)
    common = set1 & set2
    even_common = list(filter(lambda x: x % 2 == 0, common))
    return even_common
