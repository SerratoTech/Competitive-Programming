class TicTacToe:
    def __init__(self, n: int):
        self.n = n
        self.grid = [[0 for i in range(self.n)] for j in range(self.n)]

    def check_winner(self) -> int:
        for i in range(self.n):
            # check rows
            if self.grid[i][0] != 0 and all(
                self.grid[i][0] == self.grid[i][j] for j in range(self.n)
            ):
                return self.grid[i][0]
            # check columns
            if self.grid[0][i] != 0 and all(
                self.grid[0][i] == self.grid[j][i] for j in range(self.n)
            ):
                return self.grid[0][i]

        # check left diagonal
        if self.grid[0][0] != 0 and all(
            self.grid[0][0] == self.grid[i][i] for i in range(self.n)
        ):
            return self.grid[0][0]

        # check right diagonal
        if self.grid[0][self.n - 1] != 0 and all(
            self.grid[0][self.n - 1] == self.grid[i][self.n - i - 1]
            for i in range(self.n)
        ):
            return self.grid[0][self.n - 1]

        return 0

    def move(self, row: int, col: int, player: int) -> int:
        winner = self.check_winner()

        if winner > 0:
            return winner

        self.grid[row][col] = player
        winner = self.check_winner()

        return winner


# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)
