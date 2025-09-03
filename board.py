class Board:
    def __init__(self, human_player, ai_player) -> None:
        self.game_board: list[str] = ['','','',
                                            '','','',
                                            '','','']
        self.human_player = human_player
        self.ai_player = ai_player
        self.current_player = ''
    
    def display_board(self):
        for index, tile in enumerate(self.game_board, start = 1):
            if tile in ['O','X'] and index not in [3,6,9]:
                print(tile, end = ' | ')
            elif tile in ['O','X']:
                print(tile, end = '\n--|---|--\n')
            elif index not in [3,6,9]:
                print(index, end = ' | ')
            else:
                print(index, end = '\n--|---|--\n')
    
    def switch_player(self):
        match self.current_player:
            case 'O':
                self.current_player = 'X'
            case 'X':
                self.current_player = 'O'
            case '':
                self.current_player = 'X'


    def update_board(self, index: int, tile_value = None):
        try:
            self.game_board[index-1]
        except IndexError:
            print('\nNot a valid tile! Try again.')
            return
        
        
        if self.game_board[index-1] != '' and tile_value is None:
            print('Tile has already been occupied.')
            return
        
        self.game_board[index-1] = self.current_player if tile_value is None else tile_value
        
        
    def reset_board(self):
        self.game_board = ['','','',
                           '','','',
                           '','','']
        self.current_player = ''
        
def ask_for_sign() -> tuple[str,str]:
    while True:
        human_player = input('What sign will you be playing as? (X/O): ').upper()
        
        if human_player not in ['O','X']:
            print('\nNot a valid sign!')
            continue
        break
    
    match human_player:
        case 'X':
            ai_player = 'O'
        case 'O':
            ai_player = 'X'
        case _:
            raise Exception('Shouldn\'t get here.')
    
    return human_player,ai_player
    