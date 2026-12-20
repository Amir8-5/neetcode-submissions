class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        if (len(hand) % groupSize !=0):
            return False
        
        counter = {}
        for num in hand:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1
        
        i = 0
        hand.sort()
        while i < len(hand):
            cur = hand[i]
            for j in range(groupSize):

                if (cur+j in counter and counter[cur+j] > 0):
                    
                    counter[cur+j] -= 1
                    # print(f"cur:{cur}, j:{j} counter in:{counter}")
                else:
                    # print(f"cur:{cur} counter:{counter}, j:{j}")
                    return False
            
            while i < len(hand) and counter[hand[i]] == 0:
                i += 1
            
        return True

        

        # if (len(hand) % groupSize !=0):
        #     return False

        
        # counter = {}
        # for num in hand:
        #     if num in counter:
        #         counter[num] += 1
        #     else:
        #         counter[num] = 1
        
        # hand = list(set(hand))
        # hand.sort()
        # i = 0
        # while i < len(hand) - 1:
        #     cur = hand[i]
        #     end = i + groupSize
        #     start = i
        #     while start < end:
        #         if start >= len(hand) + 1:
        #             return False
        #         if counter[hand[start+1]] < counter[cur]:
        #             return False
        #         start+=1
        #         cur = hand[start]
        #     while hand[i] == 1 and i < end:
        #         i += 1
            

        # return True

        # if (len(hand) == 1 and groupSize == 1):
        #     return True
        
        # if (len(hand) % groupSize !=0):
        #     return False
        
        # if max(hand) == min(hand):
        #     return False
        
        # hand.sort()

        # groups = len(hand) / groupSize

        # res = []
        
        # while groups > 0:
        #     cur = []
        #     rest = []
        #     i = 0
        #     while len(cur) < groupSize:
        #         if i >= len(hand):
        #             return False

        #         if not cur:
        #             cur.append(hand[i])
        #         else:
        #             if hand[i] == hand[i-1]:
        #                 rest.append(hand[i])
        #             else:
        #                 if (hand[i] == cur[-1] + 1):
        #                     cur.append(hand[i])
        #         i += 1
        #     res.append(cur)
        #     groups -= 1
        #     hand = rest + hand[i:]
        #     # print(res)
        #     # print(f"rest:{rest}")
        #     # print(f"hand:{hand}")
        
        # return (groups == 0)
