class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # so first I will define my prefix
        prefix = strs[0]
    # Then I will do the looping
        for i in range(len(prefix)):
            for word in strs:
                if i == len(word) or prefix[i] != word[i]:
                    return prefix[:i]
        return prefix