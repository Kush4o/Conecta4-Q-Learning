import numpy as np

class Connect4Env:
    def __init__(self):
        self.rows = 6
        self.cols = 7
        self.board = np.zeros((self.rows, self.cols), dtype=int)
    
    def reset(self):
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        return self.get_state()
    
    def get_state(self):
        return str(self.board.tolist())
    
    def get_valid_moves(self):
        return [c for c in range(self.cols) if self.board[0][c] == 0]
    
    def step(self, col, player):
        # Encontrar la fila más baja disponible en la columna
        for r in range(self.rows-1, -1, -1):
            if self.board[r][col] == 0:
                self.board[r][col] = player
                break
                
        win = self.check_win(player)
        draw = len(self.get_valid_moves()) == 0
        done = win or draw
        
        # Sistema de recompensas
        reward = 1.0 if win else (0.5 if draw else 0.0)
        
        return self.get_state(), reward, done
        
    def check_win(self, player):
        # Horizontal
        for c in range(self.cols-3):
            for r in range(self.rows):
                if self.board[r][c] == player and self.board[r][c+1] == player and self.board[r][c+2] == player and self.board[r][c+3] == player:
                    return True
        # Vertical
        for c in range(self.cols):
            for r in range(self.rows-3):
                if self.board[r][c] == player and self.board[r+1][c] == player and self.board[r+2][c] == player and self.board[r+3][c] == player:
                    return True
        # Diagonal positiva
        for c in range(self.cols-3):
            for r in range(self.rows-3):
                if self.board[r][c] == player and self.board[r+1][c+1] == player and self.board[r+2][c+2] == player and self.board[r+3][c+3] == player:
                    return True
        # Diagonal negativa
        for c in range(self.cols-3):
            for r in range(3, self.rows):
                if self.board[r][c] == player and self.board[r-1][c+1] == player and self.board[r-2][c+2] == player and self.board[r-3][c+3] == player:
                    return True
        return False

    def render(self):
        print("\n  0 1 2 3 4 5 6")
        print(" ---------------")
        for r in range(self.rows):
            row_str = "|"
            for c in range(self.cols):
                if self.board[r][c] == 1:
                    row_str += " X" # Jugador
                elif self.board[r][c] == -1:
                    row_str += " O" # Agente
                else:
                    row_str += " ."
            print(row_str + " |")
        print(" ---------------")