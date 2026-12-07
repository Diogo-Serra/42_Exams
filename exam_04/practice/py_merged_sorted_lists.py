
def merge_two(list1: list, list2: list):
    out = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            out.append(list1[i])
            i += 1
        else:
            out.append(list2[j])
            j += 1
    return (out + list1[i:] + list2[j:])


def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    merged = []

    for lst in lists:
        merged = merge_two(merged, lst)
    return merged


print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))
