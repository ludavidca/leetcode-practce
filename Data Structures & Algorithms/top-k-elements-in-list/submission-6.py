class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for i in nums:
            count[i] += 1
        
        
        sorted_items = [(k, v) for k,v in sorted(count.items(), key=lambda item: -item[1])]

        res = []

        for i in range(k):
            res.append(sorted_items[i][0])
        
        return res
