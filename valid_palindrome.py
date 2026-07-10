def isPalindrome(s: str) -> bool:
    
    # s = ''.join(filter(lambda x: x if x.isalnum() else None, s)).lower()
    # return s == s[::-1]
    #NOTE: this ^ works but the two pointer thing seems 
    # to be the standard patterrn for this kind of problems. 
    # plus filter, join and the reversal and comparison are full list ops 
    # and would slow things down as n grows, I think.

    l, r = 0, len(s)-1
    s = s.lower()
    while l < r:
        if not s[l].isalnum():
            l+=1
            continue
        if not s[r].isalnum():
            r-=1
            continue
        if s[l] != s[r]:
            return False
        l+=1
        r-=1
    return True

