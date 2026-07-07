class Solution:
    def evalRPN(self, tokens):
        stack = []

        for token in tokens:
            if token == "+":
                a = stack.pop()
                b = stack.pop()
                stack.append(b + a)

            elif token == "-":
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)

            elif token == "*":
                a = stack.pop()
                b = stack.pop()
                stack.append(b * a)

            elif token == "/":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b / a))   # Truncate toward zero

            else:
                stack.append(int(token))

        return stack[-1]



tokens = input("Enter RPN Expression (space separated): ").split()

obj = Solution()
result = obj.evalRPN(tokens)

print("Result:", result)

