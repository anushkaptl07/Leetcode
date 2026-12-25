class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = Counter(s)
        if len(counts) <= k:
           return 0
    
        sorted_freqs = sorted(counts.values())
        
        chars_to_remove = len(counts) - k
        return sum(sorted_freqs[:chars_to_remove])