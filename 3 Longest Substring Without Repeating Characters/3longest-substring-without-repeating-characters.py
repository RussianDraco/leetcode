class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = len(s)
        
        if L == 0:
            return 0
        
        maxLen = 1

        head = 0
        tail = 0

        tracker = {s[0]: 1}

        while head < L - 1:
            head += 1
            while tracker.get(s[head], 0) >= 1:
                tracker[s[tail]] -= 1
                tail += 1
            tracker[s[head]] = tracker.get(s[head], 0) + 1

            maxLen = max(maxLen, head - tail + 1)

        return maxLen

#          +-----+
#          +-+
#             +---+
#           +--+
