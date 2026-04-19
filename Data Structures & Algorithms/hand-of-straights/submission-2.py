class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        cnt = defaultdict(int)
        for card in hand:
            cnt[card] += 1
        print(cnt)
        
        unique_nums = sorted([k for k in cnt.keys()])

        print(unique_nums)


        for num in unique_nums:
            num_cnt = cnt[num]

            if num_cnt != 0:
                for i in range(num, num+groupSize):
                    if i in cnt and cnt[i] > 0:
                        if cnt[i] - num_cnt < 0:
                            return False
                        else:
                            cnt[i] -= num_cnt
                    else:
                        return False
        
        return True


            