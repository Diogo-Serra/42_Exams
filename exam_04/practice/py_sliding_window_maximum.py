
def sliding_window_maximum(nums: list[int], k: int) -> list[int]:

    if k <= 0:
        return []
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]
