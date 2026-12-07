
def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    intersection = set(lists[0]) if lists else set()

    for i in lists[1:]:
        intersection &= set(i)
    return (sorted(intersection))

        
print(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]))
