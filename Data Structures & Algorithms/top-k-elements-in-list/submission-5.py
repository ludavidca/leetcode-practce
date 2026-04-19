class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_nums = defaultdict(int)
        res = []
        for n in nums:
            count_nums[n] += 1

        buckets = [[] for _ in range(len(nums)+1)]

        for n in count_nums:
            buckets[count_nums[n]].append(n)

        print(buckets)
        for bucket in reversed(buckets):
            print(bucket)
            for num in bucket:
                res.append(num)
                k -= 1
            if k == 0:
                return res