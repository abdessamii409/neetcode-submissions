class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        nums=[]
        op=set("*/+-")
        for e in tokens:
            if e in op:
                last = nums.pop()
                previous = nums.pop()
                match e:
                    case '*':
                        nums.append(previous * last)
                    case '/':
                        nums.append(int(previous / last))
                    case '+':
                        nums.append(previous + last)
                    case '-':
                        nums.append(previous - last)
            else:nums.append(int(e))
        return nums.pop()