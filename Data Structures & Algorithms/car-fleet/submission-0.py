class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = [(p,s) for p, s in zip(position, speed)]
        fleet.sort(reverse=True, key= lambda x: x[0])
        stack = []

        for i in range(len(fleet)):
            stack.append((target-fleet[i][0])/fleet[i][1])
            if len(stack) >= 2 and stack[-2] >= stack[-1]:
                stack.pop()

        return len(stack)
            