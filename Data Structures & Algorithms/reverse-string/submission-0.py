class Solution:
    def reverseString(self, s: List[str]) -> None:
        for i in range(len(s)//2):
            j = len(s)-(i+1) 
            k = s[i]
            s[i] = s[j]
            s[j] = k
        