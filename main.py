from board import Board, ask_for_sign
from logic import check_winner, check_for_draw, ask_for_choice, GameBot

def main():
    human_player, ai_player = ask_for_sign()
    
    board = Board(human_player=human_player,ai_player=ai_player)
    game_bot = GameBot(board)
    
    while True:
        board.display_board()
        board.switch_player()
        
        if board.current_player == board.human_player:
            tile_choice = ask_for_choice()
            board.update_board(tile_choice)
        else:
            bot_move = game_bot.find_best_move()
            board.update_board(bot_move)
            print(f'\nGameBot chose tile {bot_move}.')
        
        winner = check_winner(board.game_board)
        if winner:
            board.display_board()
            print(f'\n"{winner}" wins!')
            break
        
        if check_for_draw(board.game_board):
            board.reset_board()
            print('\nResetting the board due to a draw.')

if __name__ == '__main__':
    main()
