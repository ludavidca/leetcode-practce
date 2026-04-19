class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        else:
            diff_list = [x - y for x, y in zip(gas, cost)]
            print(diff_list)

            l = 0
            max_gas = 0
            cur = 0 
            for r in range(len(diff_list)):
                if cur <= 0:
                    l = r
                    cur = 0
                cur += diff_list[r]
                if cur > max_gas:
                    max_gas = cur
            
            return l


                
