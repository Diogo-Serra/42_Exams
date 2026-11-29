
def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    star_set = set(stars)
    constelation = []

    for row in range(dim):
        line = ""
        for col in range(dim):
            line += "*" if (row, col) in star_set else "."
        constelation.append(line)
    return constelation
