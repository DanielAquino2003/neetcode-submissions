class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        if not s: return 0
        n, left, right, total = len(s), 0, 0, 0
        freq = {}

        while right < n:
            freq[s[right]] = freq.get(s[right], 0) + 1
            
            changes =  right-left + 1 - max(freq.values())
            
            if changes > k:
                while right-left + 1 - max(freq.values()) > k:
                    freq[s[left]] = freq.get(s[left], 1) - 1
                    left +=1
            total = max(total, right - left + 1)
            right+=1

        return total