class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        unique_nums = sorted(set(nums))
        print(unique_nums)

        valid_list = []
        for i in range(len(unique_nums)-1):
            if unique_nums[i+1] - unique_nums[i] == 1:
                valid_list.append(True)
            else:
                valid_list.append(False)
        print(valid_list)

        cnt_list = []
        cnt = 1
        for i in valid_list:
            if i == True: 
                cnt +=1
            else: 
                cnt_list.append(cnt)
                cnt = 1
        cnt_list.append(cnt)
        
        return max(cnt_list)