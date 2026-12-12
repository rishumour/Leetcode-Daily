class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        for idx in range(len(nums)):
            nums[idx] = abs(nums[idx])
        nums.sort(reverse = True)
        product = 100000
        arr = [0, 0]
        i = 0
        for j in range(len(nums)):
            if i >= 2:
                break
            if nums[j] == 0:
                continue
            arr[i] = nums[j]
            i += 1
        for num in arr:
            product *= num
        return product