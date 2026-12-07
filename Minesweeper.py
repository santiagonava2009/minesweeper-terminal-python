from Logic import ignore, plant, dangerous, play, clean, set_mode, show, end, get_input

#POST INIT:
# Colors:
red = '\033[91m'
green = '\033[92m'
yellow = '\033[93m'
blue = '\033[94m'
bold = '\033[1m'
close = '\033[0m'

print(f"Welcome to the terminal {bold}Minesweeper{close}\n\n")
print(f"To play a move, write the number of row, space, and the number of column. Example:{bold}0 5{close}\n\n")
print(f"To plant or remove a Flag, write 'f' or 'F', space, the number of row, space and the number of column. Example:{bold}f 0 5{close}")

while True:
    board, to_ignore, mines, looked, danger, = [],[],[],[],dict()
    board, mines_num = set_mode()


    #INIT:
    
    game_over = False
    retry = False
    
    #show the board to the player:
    show(board)
    
    #take move of player:
    click = get_input(board)
    
    #ignore secure place, and make looked list for Coors:
    board, to_ignore = ignore(board, click[0], click[1])
    looked = []
    
    #plant mines, ignoring secure places:
    board, mines = plant(board, to_ignore, mines_num)
    
    #calculate danger of all coors, depending of amount of mines neighbors:
    board, danger = dangerous(board, mines)
    
    #play the first move:
    board, game_over = play(board, danger, mines, click[0], click[1], game_over)
    
    #clean the newborn zero:
    board, looked = clean(board, looked, danger)
    
    #show it
    show(board)


      
    #GAME FLOW:
    while not retry:
        #take move of player
        click = get_input(board) 
        
        #play the move 
        board, game_over = play(board, danger, mines, click[0], click[1], game_over)

        
        #win facts:
        nums = [' ' + str(num) + ' ' for num in range(8)]
        all = len(board) * len(board)
        open = len([[y, x] for y in range(len(board)) for x in range(len(board[y])) if board[y][x] in nums]) 
                
        #Check if the user's move is a lose or a win:
        if game_over:
            retry = end(board, mines, game_over)
                  
        elif open == all - mines_num: #win
            retry = end(board, mines, game_over)
                      
        if retry:
            break
     
           
        #clean the board
        board, looked = clean(board, looked, danger)
        #show it and repeat
        show(board)

    retry = False
    