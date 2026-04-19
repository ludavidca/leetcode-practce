class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(list)
        
        nums_count = defaultdict(int)

        for i in nums:
            nums_count[i] += 1
        

        for i in nums_count:
            res[nums_count[i]].append(i)
        
        print(res)
        
        temp_array = []
        for i in reversed(range(len(nums))):
            toadd = res[i+1]
            if len(toadd) != 0:
                for j in toadd:
                    temp_array.append(j)
                    k -= 1
            if k == 0:
                return temp_array