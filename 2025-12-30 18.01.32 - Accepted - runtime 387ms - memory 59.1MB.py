class Solution:
    def countStableSubarrays(self, capacity: List[int]) -> int:
        n = len(capacity)
        count = 0
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + capacity[i]
        
        from collections import defaultdict
        seen = defaultdict(int)
        
        for r in range(2, n):  # r starts from 2 (minimum length 3)
            # Add l = r - 2 first (so it can be matched)
            l = r - 2
            seen[(capacity[l], prefix[l])] += 1
            
            # Then check for matches
            target = prefix[r] - 2 * capacity[r]
            count += seen[(capacity[r], target)]
        
        return count