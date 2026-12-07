def palindrome_partitioner(s: str) -> int:
    n = len(s)

    if n == 0:
        return 0

    cuts = [0] * (n + 1)
    cuts[0] = -1

    for end in range(1, n + 1):
        cuts[end] = end - 1
        for start in range(end):
            if s[start:end] == s[start:end][::-1]:
                cuts[end] = min(cuts[end], cuts[start] + 1)

    return cuts[n]
