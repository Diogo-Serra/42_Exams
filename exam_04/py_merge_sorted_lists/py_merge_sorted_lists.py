
def merge_two(left, right):
    out = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return (out + left[i:] + right[j:])


def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    merged = []

    for i in lists:
        merged = merge_two(merged, i)
    return merged


print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))
