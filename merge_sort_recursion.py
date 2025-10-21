from const import my_list

def merge_sort_recursive_with_counters(arr, depth=0):
    comparisons = 0
    assignments = 0
    recursive_calls = 1

    indent = "  " * depth
    print(f"{indent}Рекурсивний виклик: {arr}")

    if len(arr) <= 1:
        return arr, comparisons, assignments, recursive_calls

    mid = len(arr) // 2
    assignments += 1

    left_half, c1, a1, r1 = merge_sort_recursive_with_counters(arr[:mid], depth + 1)
    right_half, c2, a2, r2 = merge_sort_recursive_with_counters(arr[mid:], depth + 1)

    comparisons += c1 + c2
    assignments += a1 + a2
    recursive_calls += r1 + r2

    print(f"{indent}---- Об'єднуємо підмасиви: {left_half} і {right_half}")
    merged_arr, c_merge, a_merge = merge(left_half, right_half, indent)
    comparisons += c_merge
    assignments += a_merge

    print(f"{indent}Масив після об'єднання: {merged_arr}")
    print(f"{indent}----------------------------------------------")

    return merged_arr, comparisons, assignments, recursive_calls


def merge(left, right, indent=""):
    merged_arr = []
    comparisons = 0
    assignments = 0
    i = j = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        print(f"{indent}Порівняння: {left[i]} < {right[j]}")
        if left[i] <= right[j]:
            merged_arr.append(left[i])
            i += 1
        else:
            merged_arr.append(right[j])
            j += 1
        assignments += 1

    while i < len(left):
        merged_arr.append(left[i])
        i += 1
        assignments += 1

    while j < len(right):
        merged_arr.append(right[j])
        j += 1
        assignments += 1

    return merged_arr, comparisons, assignments


print("--- РЕКУРСИВНА ВЕРСІЯ ---")
print("Початковий масив:", my_list)
print("----------------------------------------------")

sorted_list, total_comparisons, total_assignments, total_recursive_calls = merge_sort_recursive_with_counters(my_list)

print("---- Фінальний відсортований список:", sorted_list)
print(f"Загальна кількість порівнянь: {total_comparisons}")
print(f"Загальна кількість присвоювань: {total_assignments}")
print(f"Загальна кількість рекурсивних викликів: {total_recursive_calls}")
