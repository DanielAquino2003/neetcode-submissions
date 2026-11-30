class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left, right, n = 0, 0, len(s2)
        
        freq1 = {}

        for s in s1:
            freq1[s] = freq1.get(s, 0) + 1

        freq2 = {}

        while right < n:
            if s2[right] not in freq1:
                left = right+1
                right = left -1
                freq2 = {}
            else:
                freq2[s2[right]] = freq2.get(s2[right], 0) + 1
                while freq2[s2[right]] > freq1[s2[right]]:
                    freq2[s2[left]] -= 1

                    if freq2[s2[left]] == 0:
                        del freq2[s2[left]]
                    left+=1

            if freq1 == freq2:
                return True

            right+=1

        return False