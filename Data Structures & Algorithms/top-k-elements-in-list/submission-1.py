class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_dict = Counter(nums)
        sorted_dict = sorted(num_dict.items(), key=lambda x:x[1], reverse=True)
        return_array = []

        for i in range(k):
            return_array.append(sorted_dict[i][0])
        
        return return_array
