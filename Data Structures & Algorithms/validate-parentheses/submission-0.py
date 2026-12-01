class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dict1 = {"}":"{", ")":"(", "]":"["}
        set1 = set(["{", "(", "["])
        for x in s:
            if x in set1:
                stack.append(x)
            elif stack and stack[-1] == dict1[x]:
                stack.pop()
            else:
                return False
        if stack:
            return False
        else:
            return True
            
        