class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans=[]
        mp={}
        for v in strs:
            st=v
            s="".join(sorted(st))
            if s in mp:
                mp[s].append(st)
            else:
                mp[s]=[st]

                
        return list(mp.values())

        