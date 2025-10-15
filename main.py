
import sys
from gui import Game2048GUI

def main():
    size = 4
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--size' and len(sys.argv) > 2:
            try:
                size = int(sys.argv[2])
                if not (3 <= size <= 8):
                    print("Size must be between 3 and 8")
                    print("Usage: python main.py --size 4")
                    return
            except ValueError:
                print("Invalid size. Using default 4x4")
                size = 4
    
    # Create and run game
    game = Game2048GUI(size)
    game.run()

if __name__ == "__main__":
    main()