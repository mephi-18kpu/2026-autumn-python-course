"""Базовые алгоритмы сортировки."""


def bubble_sort(items: list[int]) -> list[int]:
    result = items.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(items: list[int]) -> list[int]:
    result = items.copy()
    for start in range(len(result)):
        min_index = start
        for i in range(start + 1, len(result)):
            if result[i] < result[min_index]:
                min_index = i
        result[start], result[min_index] = result[min_index], result[start]
    return result


def insertion_sort(items: list[int]) -> list[int]:
    result = items.copy()
    for i in range(1, len(result)):
        value = result[i]
        position = i - 1
        while position >= 0 and result[position] > value:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = value
    return result


def merge_sort(items: list[int]) -> list[int]:
    if len(items) <= 1:
        return items.copy()
    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(items: list[int]) -> list[int]:
    if len(items) <= 1:
        return items.copy()
    pivot = items[len(items) // 2]
    less = [value for value in items if value < pivot]
    equal = [value for value in items if value == pivot]
    greater = [value for value in items if value > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


def main() -> None:
    numbers = [8, 3, 5, 3, 9, 1, 4]
    algorithms = [
        ("Пузырьковая", bubble_sort),
        ("Выбором", selection_sort),
        ("Вставками", insertion_sort),
        ("Слиянием", merge_sort),
        ("Быстрая", quick_sort),
    ]
    print("Исходный список:", numbers)
    for name, sort in algorithms:
        print(f"{name:14} -> {sort(numbers)}")
    print("Исходный список не изменился:", numbers)


if __name__ == "__main__":
    main()
