class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        freq = [[] for i in range(len(nums)+1)]

        for n in nums:
            count[n] += 1
        print(count)
        for i, cnt in count.items():
            freq[cnt].append(i)
        
        res = []
        for i in range(len(nums), 0, -1):
            for n in freq[i]:
                res.append(n)
                k -= 1
            if k == 0:
                return res