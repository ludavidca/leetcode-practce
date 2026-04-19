class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums)+1)]

        cnt = defaultdict(int)

        for n in nums:
            cnt[n] += 1
        
        for key, val in cnt.items():
            buckets[val].append(key)
        
        res = []
        print(buckets)
        while k > 0:
            for i in reversed(range((len(buckets)))):
                for num in buckets[i]:
                    res.append(num)
                    k -= 1
                    if k == 0:
                        return res
            