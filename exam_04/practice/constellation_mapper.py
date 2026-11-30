
def constellation_mapper(stars: list, dim) -> list:
    star_set = set(stars)
    constellation = []

    for row in range(dim):
        line = ""
        for col in range(dim):
            line += "*" if (row, col) in star_set else "."
        constellation.append(line)
    return constellation
