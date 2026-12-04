class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if h < len(piles):
            return -1
        
        l, r = 1, max(piles)
        res = max(piles)
        while l <= r:
            m = l + (r - l) // 2
            
            time = 0
            for p in piles:
                time += p // m
                if p % m > 0:
                    time += 1
            if time <= h:
                res = m
                r = m - 1
            else:
                l = m + 1
                
            # print(f"{time} {h} {l} {r} {m} {res}")
        
        return res