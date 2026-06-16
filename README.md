#Description-
Maze Solver is a Python-based application that automatically solves maze images using image analysis and graph traversal techniques. 
The program converts maze images into a structured grid, identifies traversable paths and walls, and applies the Breadth-First Search (BFS) algorithm to determine the shortest path from the start to the destination.
The solved path is then visualized on a generated output image, allowing users to clearly view the optimal route through the maze.

#Features-
- Automatic maze image processing
- Conversion of images into a 40×40 grid representation
- Wall and corridor detection using pixel intensity analysis
- Shortest-path computation using Breadth-First Search (BFS)
- Visualization of solved mazes
- Support for processing multiple maze images in a single run
- Detection and handling of unsolvable mazes

#Technologies Used-
- Python 
- NumPy
- Pillow (PIL)
- Collections (Deque)
- Pathlib

#Installation-
Install the required dependencies:
python -m pip install numpy
python -m pip install pillow

#Usage-
1. Place all maze images inside the "mazes" folder.
2. Run the program:
python maze_solver.py

#Learning Outcomes-
This project demonstrates:
- Image processing fundamentals
- Grid-based problem representation
- Breadth-First Search (BFS)
- Shortest-path algorithms
- File and directory management
- Python programming with NumPy and Pillow
- Algorithmic problem solving
