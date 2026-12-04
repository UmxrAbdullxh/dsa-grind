class Solution:
    def calculate(self, s: str) -> int:
        """
        (1+(4+5+2)-3)+(6+8)
        1. Calculate everything till opening bracket and store result and op in a stack
        2. On "(", solve everything inside
        3. On ")", pop from stack and add to result with sign
        """
        result, num, sign = 0, 0, 1
        stack = []
        for c in s:
            if c.isdigit():
                num = num * 10 + int(c)
            if c in "+-":
                result += num * sign
                num = 0
                if c == "+":
                    sign = 1
                else:
                    sign = -1
            elif c == "(":
                stack.append(result)
                stack.append(sign)
                result = 0
                sign = 1
            elif c == ")": 
                result += num * sign
                result *= stack.pop() # append the outer sign
                result += stack.pop() # add the outer result
                num = 0
        return result + sign * num
        