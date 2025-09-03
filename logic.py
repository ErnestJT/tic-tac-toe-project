from board import Board

def check_winner(board: list[str]):
    
    for index in range(0,9,3):
        if board[index] == board[index + 1] == board[index + 2] and board[index] != '':
            return board[index]
    
    for index in range(3):
        if board[index] == board[index + 3] == board[index + 6] and board[index] != '':
            return board[index]
        
    if board[0] == board[4] == board[8] and board[0] != '':
        return board[0]
    
    if board[2] == board[4] == board[6] and board[2] != '':
        return board[2]
    return None

def check_for_draw(board: list[str]):
    return "" not in board

def ask_for_choice() -> int:
    while True:
        try:
            choice = int(input('\nInput your choice: '))
            print('\n')
        except ValueError:
            print('\nNot a valid number!')
            continue
        else:
            break
    return choice

class GameBot:
    def __init__(self, board: Board) -> None:
        self.board = board
    
    def get_available_moves(self, board_state: list) -> list[int]:
        return [index for index, tile in enumerate(board_state, start=1) if tile == '']
    
    def find_best_move(self) -> int:
        best_move = -1
        best_score = float('-inf')
        
        for move in self.get_available_moves(self.board.game_board):
            temp_board = self.board.game_board[:]
            temp_board[move - 1] = self.board.ai_player
            
            score = self.minimax(board_state=temp_board, is_maximizing=False)
            
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move

    def minimax(self, board_state: list[str], is_maximizing) -> float:
        winner = check_winner(board_state)
        if winner == self.board.ai_player:
            return 1  
        elif winner == self.board.human_player:
            return -1
        
        if check_for_draw(board_state):
            return 0  

        if is_maximizing:
            best_score = float('-inf')
            for move in self.get_available_moves(board_state):
                new_board_state = board_state[:]
                new_board_state[move - 1] = self.board.ai_player
                score = self.minimax(new_board_state, False)
                best_score = max(score, best_score)
            return best_score
        else: 
            best_score = float('inf')
            for move in self.get_available_moves(board_state):
                new_board_state = board_state[:]
                new_board_state[move - 1] = self.board.human_player
                score = self.minimax(new_board_state, True)
                best_score = min(score, best_score)
            return best_score