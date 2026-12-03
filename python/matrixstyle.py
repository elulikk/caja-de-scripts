# -*- coding: utf-8 -*-

import random
import time
import os
import sys

# La paleta no necesita cambios
COLOR_PALETTE = [
    "\033[92m",       # Bright green (highlight)
    "\033[32m",       # Regular green
    "\033[38;5;41m",
    "\033[38;5;40m",
    "\033[38;5;35m",
    "\033[38;5;34m",
    "\033[38;5;29m",
    "\033[38;5;28m",
    "\033[38;5;23m",
    "\033[38;5;22m",   # Darkest green
]
RESET_COLOR = "\033[0m"

# Define the matrix characters
MATRIX_CHARS = "ZORRA"

def main():
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 24

    MIN_TRAIL_LENGTH = 5
    MAX_TRAIL_LENGTH = rows - 1

    columns = [
        [
            random.randint(-rows, rows), # Iniciar en cualquier lugar para el arranque inicial
            [random.choice(MATRIX_CHARS) for _ in range(rows)],
            random.randint(MIN_TRAIL_LENGTH, MAX_TRAIL_LENGTH)
        ] for _ in range(cols)
    ]

    os.system('')

    print("\033[2J\033[?25l", end="")
    sys.stdout.flush()

    try:
        while True:
            frame_buffer = ""
            for r in range(rows):
                for c in range(cols):
                    highlight_y, char_list, trail_length = columns[c]
                    
                    frame_buffer += f"\033[{r+1};{c+1}H"
                    
                    distance = r - highlight_y
                    
                    if -trail_length < distance <= 0:
                        color_index = abs(distance)
                        if color_index >= len(COLOR_PALETTE):
                            color_index = len(COLOR_PALETTE) - 1
                        
                        color = COLOR_PALETTE[color_index]
                        char = char_list[r]
                        frame_buffer += f"{color}{char}{RESET_COLOR}"
                    else:
                        frame_buffer += " "
            
            print(frame_buffer, end="")
            sys.stdout.flush()
            
            for i in range(cols):
                columns[i][0] += 1
                
                if columns[i][0] > rows + MAX_TRAIL_LENGTH:
                    # --- CAMBIO CLAVE ---
                    # Ahora, la estela puede reiniciarse en cualquier lugar desde
                    # muy por encima de la pantalla hasta la mitad de ella.
                    columns[i][0] = random.randint(-rows, rows // 2)
                    
                    columns[i][1] = [random.choice(MATRIX_CHARS) for _ in range(rows)]
                    columns[i][2] = random.randint(MIN_TRAIL_LENGTH, MAX_TRAIL_LENGTH)
            
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("\033[?25h\033[2J\033[H", end="")
        sys.stdout.flush()
        print("Matrix effect stopped.")

if __name__ == "__main__":
    main()