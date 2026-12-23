class Solution:
    def checkMove(self, board: List[List[str]], rMove: int, cMove: int, color: str) -> bool:
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        opponent = "W" if color == "B" else "B"

        for dr, dc in directions:
            r = rMove + dr
            c = cMove + dc
            count = 0

            while 0 <= r < 8 and 0 <= c < 8:
                if board[r][c] == opponent:
                    count += 1

                elif board[r][c] == color:
                    if count >= 1:
                        return True
                    break

                else:
                    break

                r += dr
                c += dc

        return False
        #time and space is O(1) and O(1 ) respectively