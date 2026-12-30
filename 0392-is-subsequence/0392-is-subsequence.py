class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
    # First we initilize the two pointers
        pointer_s = 0
        pointer_t = 0
    # now we check the conditions and do the loops
        while pointer_s < len(s) and pointer_t < len(t):
            if s[pointer_s] == t[pointer_t]:
                pointer_s += 1
            pointer_t += 1
        return pointer_s >= len(s)
        