class Solution:
    def reverseWords(self, s: str) -> str:
        
        x=s.split() #["the","sky","is","blue"]

        return " ".join(x[::-1])  #["blue","is"] -> after join "blueissky" join with "  " "blue is sky"