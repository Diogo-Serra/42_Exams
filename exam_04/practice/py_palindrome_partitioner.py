
def palindrome_partitioner(s: str) -> int:
    if not s:
        return 0

    cuts = [-1] + [0] * len(s)

    for end in range(1, len(s) + 1):
        cuts[end] = min(
            cuts[start] + 1
            for start in range(end)
            if s[start:end] == s[start:end][::-1]
        )

    return cuts[-1]
