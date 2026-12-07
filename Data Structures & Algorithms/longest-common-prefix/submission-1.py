class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        string = ""
        for j in range(len(strs[0])):
            for i in range(len(strs)):
                if j >= len(strs[i]) or strs[0][j] != strs[i][j]:
                    return string
            string += strs[0][j]
        return string


        