
def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    star_set = set(stars)
    constellation = []

    for row in range(dim):
        line = ""
        for col in range(dim):
            line += "*" if (row, col) in star_set else "."
        constellation.append(line)
    return constellation


print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))
