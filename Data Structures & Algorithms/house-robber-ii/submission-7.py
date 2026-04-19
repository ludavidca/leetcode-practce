class Solution:
    def rob(self, nums: List[int]) -> int:
        res = []

        if len(nums) - 3 <= 0:
            return max(nums)


        for i in range(2):
            temp_nums = nums[i:len(nums)-1+i]
            print(temp_nums)

            if len(temp_nums) - 3 < 0:
                return max(temp_nums)

            temp_nums[len(temp_nums)-3] += temp_nums[len(temp_nums)-1]
            for i in range(len(temp_nums)-4,-1,-1):
                temp_nums[i] += max(temp_nums[i+2], temp_nums[i+3])
            
            res.append(max(temp_nums[0], temp_nums[1]))
        
        return max(res)