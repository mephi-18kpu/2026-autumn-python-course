import importlib.util

def load_module(file_name, module_name):
    spec = importlib.util.spec_from_file_location(module_name, file_name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

t1 = load_module("t1.py", "t1")
t2 = load_module("t2.py", "t2")
t3 = load_module("t3.py", "t3")
t4 = load_module("t4.py", "t4")
t5 = load_module("t5.py", "t5")

def run_tests():
    assert t1.count_positive([1, -2, 3, 0, 5]) == 3
    assert t1.count_positive([-1, -2]) == 0
    print("Задание 1: OK")

    assert t2.filter_above_threshold([1, 5, 2, 8, 3], 4) == [5, 8]
    assert t2.filter_above_threshold([1, 2], 10) == []
    print("Задание 2: OK")

    assert t3.count_error_codes(['A', 'B', 'A', 'C', 'A']) == {'A': 3, 'B': 1, 'C': 1}
    assert t3.count_error_codes([]) == {}
    print("Задание 3: OK")

    assert t4.count_unique_sensors([1, 2, 2, 3, 1]) == 3
    assert t4.count_unique_sensors([]) == 0
    print("Задание 4: OK")

    assert t5.add_item(1) == [1]
    assert t5.add_item(2) == [2]
    assert t5.add_item(3, [10]) == [10, 3]
    print("Задание 5: OK")

    print("\nВсе тесты успешно пройдены!")

if __name__ == "__main__":
    run_tests()