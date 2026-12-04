from sortedcontainers import SortedDict

class MinStack:

    def __init__(self):
        self.__stack = []
        self.__sorted = SortedDict()

    def push(self, val: int) -> None:
        self.__stack.append(val)
        self.__sorted[val] = self.__sorted.get(val, 0) + 1

    def pop(self) -> None:
        if self.__stack:
            val = self.__stack.pop()
            self.__sorted[val] -= 1

            if self.__sorted[val] == 0:
                del self.__sorted[val]

    def top(self) -> int:
        if self.__stack:
            return self.__stack[-1]

    def getMin(self) -> int:
        if self.__stack:
            return next(iter(self.__sorted))