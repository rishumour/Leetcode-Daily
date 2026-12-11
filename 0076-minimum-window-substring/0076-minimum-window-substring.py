class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count1 = defaultdict(int)   
        count2 = Counter(t)
        need = set(t)
        res = ""                
        start = 0
        for end in range(len(s)):   
            if s[end] in need:
                count1[s[end]] += 1
            
            while all(count1[ch] >= count2[ch] for ch in need):
                if res == "" or (end - start + 1) < len(res):
                    res = s[start : end + 1]
                
                if s[start] in need:
                    count1[s[start]] -= 1
                start += 1
                
        return res