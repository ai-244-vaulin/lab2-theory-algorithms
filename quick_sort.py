from const import my_list

def quicksort(a, l, r, depth=0):
    comparisons = 0
    assignments = 0
    recursive_calls = 1
    indent = "  " * depth
    print(f"{indent}Виклик quicksort(a, {l}, {r}) → {a[l:r+1]}")

    if l < r:
        q, c1, a1 = partition(a, l, r, depth)
        comparisons += c1
        assignments += a1
        print(f"{indent}Після partition: {a}, q = {q}")
        c2, a2, r2 = quicksort(a, l, q, depth + 1)
        c3, a3, r3 = quicksort(a, q + 1, r, depth + 1)
        comparisons += c2 + c3
        assignments += a2 + a3
        recursive_calls += r2 + r3
    else:
        print(f"{indent}База рекурсії досягнута для {a[l:r+1]}")
        return 0, 0, 0

    return comparisons, assignments, recursive_calls


def partition(a, l, r, depth=0):
    indent = "  " * depth
    comparisons = 0
    assignments = 0
    pivot = a[l]
    assignments += 1
    i = l - 1
    j = r + 1
    assignments += 2
    print(f"{indent}partition(a, {l}, {r}), pivot = {pivot}")

    while True:
        i += 1
        assignments += 1
        while a[i] < pivot:
            comparisons += 1
            i += 1
            assignments += 1
        comparisons += 1

        j -= 1
        assignments += 1
        while a[j] > pivot:
            comparisons += 1
            j -= 1
            assignments += 1
        comparisons += 1
        comparisons += 1

        if i >= j:
            print(f"{indent}Розділення завершено: {a[l:r+1]}, q = {j}")
            return j, comparisons, assignments

        print(f"{indent}Обмін a[{i}]={a[i]} ↔ a[{j}]={a[j]}")
        a[i], a[j] = a[j], a[i]
        assignments += 3


original_list = my_list.copy()
print("Початковий список:", original_list)
print("----------------------------------------------")

total_comparisons, total_assignments, total_recursive_calls = quicksort(my_list, 0, len(my_list) - 1)

print("----------------------------------------------")
print("Відсортований список:", my_list)
print(f"Загальна кількість порівнянь: {total_comparisons}")
print(f"Загальна кількість присвоювань: {total_assignments}")
print(f"Загальна кількість рекурсивних викликів: {total_recursive_calls}")
