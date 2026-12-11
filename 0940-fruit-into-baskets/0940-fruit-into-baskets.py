class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        freq = dict()
        start = 0
        for end in range(len(fruits)):
            if fruits[end] not in freq:
                freq[fruits[end]] = 1
            else:
                freq[fruits[end]] += 1
            if len(freq) > 2:
                freq[fruits[start]] -= 1
                if freq[fruits[start]] < 1:
                    del freq[fruits[start]]
                start += 1
        return end - start + 1