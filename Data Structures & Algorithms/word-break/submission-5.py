class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False for _ in range(len(s) + 1)]
        dp[0] = True
        
        for i in range(len(s)):
            j = i + 1
            for word in wordDict:
                if j >= len(word):
                    # print(f"{s[j - len(word) : j]} {word}")
                    if s[j - len(word) : j] == word:
                        dp[j] = dp[j - len(word)]
                        if dp[j]:
                            break
            # print(dp)
        return dp[-1]