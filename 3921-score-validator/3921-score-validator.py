class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        score,counter=0,0
        for s in events:
            if counter==10:
                break
            if s=="1":
                score+=1
            elif s=="2":
                score+=2
            elif s=="3":
                score+=3
            elif s=="4":
                score+=4
            elif s=="6":
                score+=6
            elif s=="W":
                counter+=1
            elif s=="WD" or s=="NB":
                score+=1
        return [score,counter]    