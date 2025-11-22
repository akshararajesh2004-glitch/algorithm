# -------- Subset Sum (recursive backtracking) --------
def subset_sum(nums, target):
    def rec(i, s):
        if s == target: return True
        if i == len(nums) or s > target: return False
        return rec(i+1, s+nums[i]) or rec(i+1, s)
    return rec(0, 0)

# -------- Partition Problem using Subset Sum reduction --------
def can_partition(nums):
    total = sum(nums)
    if total % 2 != 0: 
        return False
    return subset_sum(nums, total // 2)

# -------- Demo --------
if __name__ == "__main__":
    nums = [3, 1, 5, 9, 12]
    target = 9

    print("Numbers:", nums)
    print("Subset Sum target =", target, "->", subset_sum(nums, target))

    print("Can Partition? ->", can_partition(nums))
