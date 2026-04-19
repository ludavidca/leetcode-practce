class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [[p,s] for p,s in zip(position, speed)]
        pairs.sort(key= lambda x : x[0], reverse=True)
        stack = [] #pair, time


        for pair in pairs:
            time = (target-pair[0]) / pair[1]
            if not stack or time > stack[-1][1]:
                stack.append([pair, time])
            
        return len(stack)