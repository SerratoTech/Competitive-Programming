class TicTacToe:
    def __init__(self, n: int):
        self.n = n
        self.rows = [0 for _ in range(self.n)]
        self.columns = [0 for _ in range(self.n)]
        self.diagonal = 0
        self.anti_diagonal = 0

    def move(self, row: int, col: int, player: int) -> int:
        delta = 1 if player == 1 else -1

        self.rows[row] += delta
        self.columns[col] += delta

        if row == col:
            self.diagonal += delta

        if row + col == self.n - 1:
            self.anti_diagonal += delta

        targets = (
            self.diagonal,
            self.anti_diagonal,
            self.rows[row],
            self.columns[col],
        )

        if self.n in targets or -self.n in targets:
            return player

        return 0


# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)
