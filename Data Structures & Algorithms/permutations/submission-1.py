class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # result array
        res = []


        #recursion function
        def dfs(cur_list: List[int], remain: List[int]):
            if len(cur_list) == len(nums):
                res.append(cur_list.copy())
                return

            #iterate through all possible next answers
            for n in remain:
                left = remain.copy()
                cur_list.append(n)
                left.remove(n)

                print(cur_list, left)

                dfs(cur_list, left)
                cur_list.pop()
        
        dfs([], nums)

        
        return res