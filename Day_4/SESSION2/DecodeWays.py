def decodeWays(str):
    if not str or str=='0':
        return 0
    n=len(str)
    dp=[0]*(n+1)
    for i in range(2,n+1):
        # Single digit
        oneDigit=int(str[i-1:i])
        
        if 1<= oneDigit<=9:
            dp[i]=dp[i]+dp[i-1]
            
        #Two Digit
        twoDigit = int(str[i-2:i])
        if 10<=twoDigit<=26:
            dp[i]=dp[i]+dp[i-2]
    return dp[n]