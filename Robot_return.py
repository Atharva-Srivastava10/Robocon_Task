class Solution:
    def judgeCircle(self, moves: str) -> bool:
        count_r= moves.count("R")
        count_l= moves.count("L")
        count_u= moves.count("U")
        count_d= moves.count("D")

        if count_r==count_l and count_u==count_d:
            return True
        else:
            return False
