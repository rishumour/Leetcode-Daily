class Solution:
    def getSubarrayBeauty(self, nums, k, x):

        freq = [0] * 101
        ans = []

        # Build first window
        for i in range(k):
            freq[nums[i] + 50] += 1

        # Find x-th smallest negative
        def findBeauty():
            count = 0

            for i in range(50):
                count += freq[i]

                if count >= x:
                    return i - 50

            return 0

        ans.append(findBeauty())

        # Slide the window
        for i in range(k, len(nums)):

            freq[nums[i-k] + 50] -= 1

            freq[nums[i] + 50] += 1

            ans.append(findBeauty())

        return ans