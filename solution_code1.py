"""
                       The Enigma of Professor SS Lachure's PC 
                                  Maze Solver 
"""
     #there are a total of 8 major code snippets 
     #every comment at the start of the code blocks summarizes what the code does.
     #KINDLY INSTALL THE REQUIRED DEPENDENCIES ON YOUR TERMINAL BEFORE RUNNING THE PROGRAM
"""                   python -m pip install numpy
                      python -m pip install pillow                   

"""
#1
"""                             Dependencies:                               """    

import sys
 #used for program exit and error reporting
from collections import deque
#used for BFS Queue, we have used the popleft() Function for efficient pixel search.
from pathlib import Path
#used for handling file paths and directories in cross-platform way
import numpy as np
#used for boolean maze arrays, RGB image buffers, fast pixel indexing,etc
from PIL import Image
 #used for image input/output and conversion of the NumPy arrays

#--------------------------------------------------------------------------------------
#2
"""                             Constants:                                  """
MAZES_DIR = Path("mazes")
ANSWERS_DIR = Path("answers")
MOD = 10**9 + 7
CELL_SIZE = 20
GRID_SIZE = 40
IMAGE_SIZE = CELL_SIZE * GRID_SIZE #800*800 pixels
FREE = 0
WALL = 1
WHITE_LIMIT = 180  #180/255 ≈ 0.70(≈70% brightness) 
 #a single fixed threshold is used as a middle-ground for simplification
 #(trying to avoid otsu thresholding for simplification of cleaning proccess of mazes)
FREE_RATIO_LIMIT = 0.5
WALL_RED = (255, 0, 0)           #walls are in red 
PATH_GREEN = (0, 255, 0)         #path is in green
CORR_WHITE = (255, 255, 255)     #open corridors are pure white
#--------------------------------------------------------------------------------------
#3
"""
this code snippet allow us to read one maze image and 
convert it into a 40x40 grid of 0s and 1s.
where 0 means free path and 1 represents a wall
"""

def load_cell_grid(img_path: Path) -> np.ndarray:
  
    img = Image.open(img_path).convert("RGB")
    img = img.resize((IMAGE_SIZE, IMAGE_SIZE))
    arr = np.array(img, dtype=np.uint8)    
    #Converts the image into a NumPy array.
    # now, our image can be treated as pixel data with 
    # 800 X 800 X3 (height X width X RGB VALUES)

    grid = np.ones((GRID_SIZE, GRID_SIZE), dtype=np.uint8)
    #first assume every cell is a wall.
    for row in range(GRID_SIZE):
        #Loops through all rows from 0 to 39
        for col in range(GRID_SIZE):
        #For each row, loops through all columns from 0 to 39
        #Alogether, all the 1600 cells are visited by these two loops

            top = row*CELL_SIZE
            #Calculates the top pixel position of the current cell
            left = col*CELL_SIZE
            #Calculates the left pixel position of the current cell

            cell = arr[top:top+CELL_SIZE, left:left+CELL_SIZE]
            #Extracts one 20 x 20 block from the image
            #most imp step for handling each maxe individually

            white_pixels = np.all(cell>=WHITE_LIMIT, axis=2)
            #a pixel is considered white if its RGB values are all at least 180
            #Creates a 20x20 True/False grid.(where true=white, false=not white)

            free_ratio = np.count_nonzero(white_pixels) / (CELL_SIZE * CELL_SIZE)
            #Counts how many pixels in the 20 x 20 cell are white

            if free_ratio>=FREE_RATIO_LIMIT:
                grid[row, col]=FREE

    grid[0, 0] = FREE 
    #Forces the top-left cell to be free i.e. the START
    grid[GRID_SIZE - 1, GRID_SIZE - 1] = FREE
    #Forces the ending cell to be free.
    return grid
    #Returns the final cleaned 40 x 40 grid

#--------------------------------------------------------------------------------------
#4
"""
    this code snippet shows the use of Breadth-First Search (BFS),
    to find the shortest path from the first cell to the last cell
"""
def bfs(grid: np.ndarray) -> list[tuple[int, int]] | None:
    start:tuple[int, int]=(0, 0)
    end:tuple[int, int]=(GRID_SIZE - 1, GRID_SIZE - 1)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] 
            # movements-up,down,left,right
    
    parent: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
     # start is mapped to none since it has no root.
    queue: deque[tuple[int, int]] = deque([start])

    while queue: # follows the first in first out algorithm
        current = queue.popleft()

        if current==end:
            return reconstruct_path(parent, end)

        row, col = current
        for dr, dc in directions: #examining every possible direction
            nr = row + dr         # computing the new  neighbour
            nc = col + dc 
            neighbor=(nr, nc)    # neighbour coordinate 

            if (
                0 <= nr < GRID_SIZE       # if neighbour lies within the image 
                and 0 <= nc < GRID_SIZE
                and grid[nr, nc]==FREE   # is not a wall
                and neighbor not in parent  # has not been previsited
              ):
                parent[neighbor]=current
                queue.append(neighbor)        # adding the neighbour to the BFS Queue

    return None           # if the queue empties without finding end return none

#--------------------------------------------------------------------------------------
#5
"""
     this code snippet helps us in conversion of the parent map 
      created during BFS into the final list of coordinates for the maze path
      by walking backward from end to start
"""
def reconstruct_path(parent: dict[tuple[int, int], tuple[int, int] | None],
                     end: tuple[int, int],) -> list[tuple[int, int]]:
    path = []
    node: tuple[int, int] | None = end

    while node is not None: #since start was assigned none as parent
        path.append(node)  #adding the current cell to the path list
        node = parent[node] #jumping to the previous cell in the path

    path.reverse()   #since BFS builds path from end to start,we need to reverse it 
    return path      # we are now ready with the final solution route

#--------------------------------------------------------------------------------------
#6
"""
    this code snippet is responsible for the cooking of final 800x800 coloured maze image ,
     handling both the solvable and the unsolvable mazes.
"""

def draw_solution(grid: np.ndarray, path: list[tuple[int, int]] | None) -> Image.Image:
    if path is None:
        img = Image.open("impossible.png").convert("RGB") #unsolvable maze
        return img.resize((IMAGE_SIZE, IMAGE_SIZE))

    out = np.zeros((IMAGE_SIZE, IMAGE_SIZE, 3), dtype=np.uint8) # creates a blank RGB image
    out[:] = WALL_RED   #initially, the whole maze is treated as wall.

    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            top = row*CELL_SIZE
            left = col*CELL_SIZE
            color = CORR_WHITE if grid[row, col]==FREE else WALL_RED
            out[top:top+CELL_SIZE, left:left+CELL_SIZE] = color
            #Colors the full 20 x 20 pixel block for that cell

    for row, col in path:
        top = row*CELL_SIZE
        left = col*CELL_SIZE
        out[top:top+CELL_SIZE, left:left+CELL_SIZE] = PATH_GREEN
        #Colors that path cell green

    return Image.fromarray(out)  #responsible for the conversion of the NumPy RGB array 
                                #into the PIL Image 
#--------------------------------------------------------------------------------------
#7
"""
    this is the most crucial code snippet,
    it contains the main code that orchestrates the entire maze-solving pipeline
"""
def main() -> None:
    if not MAZES_DIR.exists(): #checks whether the MAZES directory exists or not
        print(f"ERROR: '{MAZES_DIR}' folder not found.", file=sys.stderr)
        sys.exit(1)

    ANSWERS_DIR.mkdir(exist_ok=True)   
    #creates the ANSWERS directory if it does't exists

    maze_files = sorted(MAZES_DIR.glob("*.png")) 
    #it collects all the mazes files from the folder

    if not maze_files:
        print(f"ERROR: No .png files in '{MAZES_DIR}'.", file=sys.stderr)
        sys.exit(1)
     #checks whether the MAZE files exists or not

    print(f"Found {len(maze_files)} maze(s). Processing...\n")

    password = 1  #intialising the counters
    solvable = 0
    unsolvable = 0

    for img_path in maze_files:
        print(f"  {img_path.name} ... ", end="", flush=True)

        grid = load_cell_grid(img_path)
        path = bfs(grid)
        result = draw_solution(grid, path)
        result.save(ANSWERS_DIR / img_path.name)
        #saves the coloured mazes to the answers folder

        if path is None:
            unsolvable += 1
            print("UNSOLVABLE")
        else:
            cells = len(path)
            password = (password*cells) % MOD    #password calculation
            solvable += 1
            print(f"SOLVED - {cells} cells")

    print()  #this part is responsible for the output you see on your terminal
    print(f"  Solvable   : {solvable}")
    print(f"  Unsolvable : {unsolvable}")
    print(f"  Total      : {solvable + unsolvable}")
    print(f"\n  FINAL PASSWORD: {password}")
    print()

    with open("password.txt","w") as f:    #creates a text document for storing the password
        f.write(str(password) + "\n")

    print("  password.txt written.")

#--------------------------------------------------------------------------------------
#8
if __name__ == "__main__":
    main()

#--------------------------------------------------------------------------------------
# And we are done!!!
#THANK YOU FOR YOUR PATIENCE <3 :))) 
