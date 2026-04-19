class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for num in nums:
            cnt = 0
            for num2 in nums:
                if num2 == num:
                    cnt +=1

            if cnt >= 2:
                return True           

        return False