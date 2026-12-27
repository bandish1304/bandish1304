class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
    # so first we have to initialize our two pointers for needles and Haystack
        i = 0
        j = 0
        while i < len(haystack) and j < len(needle):
    # we have to make a starting point for haystack in order to determine which index does it started
            start = i
            while  i < len(haystack) and j < len(needle) and haystack[i] == needle[j]:
                i += 1
                j += 1
            if j == len(needle):
                return start  # this return is the first index of start
            i = start + 1
            j = 0
        return -1