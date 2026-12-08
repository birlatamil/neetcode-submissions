class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in strs:
            s += "(*)" + i
        return s

    def decode(self, s: str) -> List[str]:
        s = s.rstrip()
        l = s.split("(*)")
        return l[1:]
