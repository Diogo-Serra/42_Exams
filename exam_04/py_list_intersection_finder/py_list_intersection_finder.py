
def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    intersection = set(list[0]) if lists else set()

    for i in lists[1:]:
        intersection &= set(i)
    return sorted(intersection)
