class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
        s_dict = {}# pattern[i] : val
        
        if len(s.split()) != len(pattern):
            return False
        for i, val in enumerate(s.split()):
            if pattern[i] not in s_dict:
                if val not in s_dict.values():
                    s_dict[pattern[i]] = val
                else: return False
            else:
                if s_dict[pattern[i]] == val:
                    continue
                else:
                    return False
        return True