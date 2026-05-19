def filename_verification():
    while True:
        file = input("Enter a filename: ")
        try:
            with open(file, 'r') as f:
                data = [line.strip().split() for line in f]

                if not data or any(len(row) != len(data) for row in data):
                    print("Error: Invalid file format.")
                    continue  

                return data  

        except FileNotFoundError: 
            print("Error: File not found. Try again.")
        except PermissionError:    
            print("Error: No permission to access this file.")
        except Exception:
            print("Error: Invalid input. Try again.")

def validate_latin_square(board):
    if not board:
        print("Error: No board data provided.")
        return False

    size = len(board)
    main_set = set(board[0]) 

    for row in board:
        if len(row) != size or set(row) != main_set:
            print("Error: Invalid row.")
            return False

    for col in range(size):
        if {board[row][col] for row in range(size)} != main_set:
            print("Error: Invalid column.")
            return False

    print("Valid Latin Square!")
    return True

def save_valid_board(file, board):
    with open(file, "w") as f:
        f.writelines(" ".join(row) + "\n" for row in board)
    print("Valid board saved.")

if __name__ == '__main__': 
    saved_board = filename_verification()  

    if validate_latin_square(saved_board):
        save_valid_board("validated_board.txt", saved_board)
