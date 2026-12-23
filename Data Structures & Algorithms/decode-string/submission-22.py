class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        

        for c in s:
            if c == "]":
                char = ""
                while stack and stack[-1] != "[":
                    char = stack.pop() + char
                
                digit = ""
                stack.pop()
                while stack and stack[-1].isdigit():
                    digit = stack.pop() + digit
                
                stack.append(char * int(digit))
            else:
                stack.append(c)
        return "".join(stack)


        