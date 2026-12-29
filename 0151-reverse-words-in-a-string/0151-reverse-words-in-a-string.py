class Solution:
    def reverseWords(self, s: str) -> str:
    # so first remove the extra space
        s = s.strip()
    # then seperate the words
        word = s.split()
    # then reverse the words
        reverse_words = word[::-1]
    # and then return
        return' '.join(reverse_words)