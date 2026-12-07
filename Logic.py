from random import sample
import os

# Colors:
red = '\033[91m'
green = '\033[92m'
yellow = '\033[93m'
blue = '\033[94m'
bold = '\033[1m'
close = '\033[0m'



def get_input(self: list[list]) -> list:
    """
This function checks if the move of player is a valid move in the board.
    """
    while True:
        act = input("\nInsert move: ")
        try:
            coor = list(map(int, act.split()))
            if self[coor[0]][coor[1]] != '   ':
                print(f"You can't play in {bold}{coor[0]} {coor[1]}{close}.") 
            else:
                return [coor[0], coor[1]]
        except:
            try:
                if 'f' in act or 'F' in act:
                    coor = [int(act.split()[1]), int(act.split()[2])]
                    nums = [' ' + str(num) + ' ' for num in range(8)]
                    if self[coor[0]][coor[1]] in nums:
                        print(f"You can't plant a flag in {bold}{coor[0]} {coor[1]}{close}.")
                    elif self[coor[0]][coor[1]] == ' F ':
                        self[coor[0]][coor[1]] = '   '
                        show(self)
                    else: #the coor is empty:
                        self[coor[0]][coor[1]] = ' F '
                        show(self)
                else:
                    print(f"{bold}{act}{close} is not a valid coordinate in the board.")
            except:
                print(f"{bold}{act}{close} is not a valid coordinate in the board.")
                  


def show(self: list[list]) -> None:
    """
This function creare a cute version of the matrix board for the user view.
    """   
    
    os.system('cls' if os.name == 'nt' else 'clear')
    view = [row.copy() for row in self]
    danger_colors = {
        0: '',
        1: "\033[38;5;21;1m",   # Azul brillante
        2: "\033[38;5;28;1m",   # Verde bosque
        3: "\033[38;5;196;1m",  # Rojo vivo
        4: "\033[38;5;18;1m",   # Azul marino oscuro
        5: "\033[38;5;88;1m",   # Granate / Rojo oscuro
        6: "\033[38;5;30;1m",   # Verde azulado (Teal / Cian oscuro)
        7: '\033[1m',  # Negrita
        8: "\033[38;5;244;1m" # Gris medio
    }
    #applying colors for all numbers:
    for y in range(len(view)):
        for x in range(len(view[y])):
            nums = [' ' + str(num) + ' ' for num in range(8)]
            if view[y][x] in nums:
                view[y][x] = f'{danger_colors[int(view[y][x])]}{view[y][x]}{close}'
            elif view[y][x] == ' F ':
                view[y][x] = f' {yellow}F{close} '
    
    #apply box separators:                       
    rows = [f"{bold}|{close}".join(row) for row in view]
    lines = 0
    columns = '   '.join([f'{bold}{str(n)}{close}' for n in range(len(view))])
    print(f"    {columns}")
    for row in rows:
        if lines > 9: #less space because the number is physical bigger.
            print(f"{bold}{str(lines)}{close} {row}")
        else: #normal case.
            print(f"{bold}{str(lines)}{close}  {row}")
        if lines < len(view)-1:
            print('   ' + f"{bold}——{close}"*(len(view)*2))
            lines +=1
            
            
            
def set_mode() -> tuple:
    """
This functions show the differents game modes, and get an answer from the user to choose the board size and the amount of mines.
    """
    global mode 
    mode = False
    while True:        
        game_mode = input(f"""
        Select difficult:
        • {green}Easy{close}
        • {yellow}Medium{close}
        • {red}Hard{close}
        """)
           
        if game_mode == 'Easy':
            board = [['   ' for coor in range(7)] for row in range(7)]
            mines_num = 10
            break
        elif game_mode == 'Medium':
            board = [['   ' for coor in range(9)] for row in range(9)]
            mines_num = 15
            break
        elif game_mode == 'Hard':
            board = [['   ' for coor in range(11)] for row in range(11)]
            mines_num = 30
            break
        else:
            print(f"'{bold}{game_mode}{close}' isn't a valid game mode. Please write 'Easy', 'Medium' or 'Hard'.")
    
    return board, mines_num


def ignore(self: list[list], y: int, x: int) -> tuple:
    """
This function takes the first click of the player and ignore its position and neighbors adding a 0.
    """   
    #neighbors coors in the matrix:
    neighbors = [
        [y-1, x-1], #up left
        [y-1, x], #up 
        [y-1, x+1], #up right
            
        [y, x-1], #left 
        [y, x+1], #right 
            
        [y+1, x-1], #down left
        [y+1, x], #down 
        [y+1, x+1] #down right
    ]

    limit = len(self)
    legal = [coor for coor in neighbors if -1 not in coor and limit not in coor] #filter board limits
    
    #apply ignore:
    to_ignore = []
    for coor in legal:
         
         to_ignore.append((coor[0], coor[1])) #neighbors
    to_ignore.append((y, x)) #center
    
    return self, to_ignore
    


def plant(self: list[list], to_ignore: list[tuple], mines_num: int) -> list[tuple]:
    """
This functions takes the list of coors to ignore and plant mines in other places with random.
    """
    limit = len(self)
    valid_coors = [(y, x) for y in range(limit) for x in range(limit)] #all coors
     
     #ignore secure places removing it from coors to plant.
    for coor in to_ignore: 
        valid_coors.remove(coor)
    mines = sample(valid_coors, mines_num) #generate k mines      
        
    return self, mines
    


def dangerous(self: list[list], mines: list[tuple]) -> dict:
    """
This functions takes the mines list to calculate all numbers of danger per square in the board.
   """
    danger = dict()
    for y in range(len(self)):
        for x in range(len(self[y])):
            if (y, x) in mines:
                continue
                
            #else, evaluate:
            neighbors = [
                [y-1, x-1], #up left
                [y-1, x], #up 
                [y-1, x+1], #up right
               
                [y, x-1], #left 
                [y, x+1], #right 
                    
                [y+1, x-1], #down left
                [y+1, x], #down 
                [y+1, x+1] #down right
            ]
            limit = len(self)
            neighbors = [coor for coor in neighbors if -1 not in coor and limit not in coor] #filter board limits
            k = 0
            for nei in neighbors:
                if (nei[0], nei[1]) in mines:
                    k += 1
            danger[(y, x)] = ' ' + str(k) + ' '                
  
    return self, danger



def play(self: list[list], danger: list[tuple], mines: list[tuple], y: int, x: int, game_over: bool) -> tuple:
    """
This function takes the move of the player and print it in the board, and if the box has a mine, it's game over.
    """
    if (y, x) in danger: 
        self[y][x] = danger[(y, x)]
    elif (y, x) in mines:
        self[y][x] = f" \033[38;5;196;1mX{close} "
        mines.remove((y, x))
        game_over = True       
    return self, game_over
      
 
                       
def clean(self: list[list], looked: list[tuple], danger: dict) -> tuple:
    """
This function checks the board, if there's a zero, and not had been looked, clean it neighbors.
    """
    
    limit = len(self)
    changes = False
    
    #while loops < limit:
    while True:
        changes = False
        for y in range(len(self)):
            if ' 0 ' in self[y]:
                for x in range(len(self[y])):
                    if self[y][x] == ' 0 ' and (y, x) not in looked:
                        changes = True
                        looked.append((y, x)) 
                        neighbors = [
                            [y-1, x-1], #up left
                            [y-1, x], #up 
                            [y-1, x+1], #up right
                           
                            [y, x-1], #left 
                            [y, x+1], #right 
                                
                            [y+1, x-1], #down left
                            [y+1, x], #down 
                            [y+1, x+1] #down right
                        ]
                        
                        neighbors = [coor for coor in neighbors if -1 not in coor and limit not in coor] #filter board limits
                        for nei in neighbors:
                            if (nei[0], nei[1]) in danger:
                                self[nei[0]][nei[1]] = danger[(nei[0], nei[1])]
                            else: #that means, the neighbor is a mine
                                continue
                    else: #that means, this coor is mine or has been looked before.
                        continue
            else: #that means, there's not a 0 in this row:
                continue
        if not changes:
            return self, looked # that means, we didn't apply changes in this loop.
        
        
                      
def end(self: list[list], mines: list[tuple], game_over: bool) -> bool:
    for mine in mines:
        self[mine[0]][mine[1]] = f" {red}X{close} "
    show(self)
 
    while True:   
        if game_over:
            action = input(f"""
=== {red}Game Over{close} ===
What would you like to do?
• {green}Retry{close}
• {red}Exit{close}
""")
        else: #WIN
            action = input(f"""
=== {green}You Win!{close} ===
What would you like to do?
• {green}Retry{close}
• {red}Exit{close}
""")
        if action == 'Retry':
            return True
        elif action == 'Exit':
            exit()      
        else:
            print(f"{bold}'{action}'{close} is not an action, please write 'Retry', 'Mode' or 'Exit'.")
                                                                                                                                         