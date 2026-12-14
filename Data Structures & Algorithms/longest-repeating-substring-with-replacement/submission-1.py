class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d=defaultdict(int)
        maxcount=0
        l=0
        for r in range(len(s)):
            d[s[r]]+=1
            length=(r-l+1)
            cost=length-max(d.values())
            if cost<=k:
                maxcount=max(maxcount,length)
            else:
                while(cost>k):
                    d[s[l]]-=1
                    l+=1
                    length-=1
                    cost=length-max(d.values())
                maxcount=max(maxcount,length)
        return maxcount