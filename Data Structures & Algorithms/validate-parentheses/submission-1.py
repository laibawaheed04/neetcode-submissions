class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) <= 1:
            return False
        
        stack = []
        for bracket in s:
            if bracket in "({[":
                stack.append(bracket)
            elif bracket == ')':
                if stack and stack[-1] == "(":
                    stack.pop()
                else:
                    return False
            elif bracket == '}':
                if stack and stack[-1] == "{":
                    stack.pop()
                else:
                    return False
            elif bracket == ']':
                if stack and stack[-1] == "[":
                    stack.pop()
                else:
                    return False
            else:
                return False
            
        return len(stack) == 0