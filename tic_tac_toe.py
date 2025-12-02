import datetime
import os

# Файл для записи результатов
directory_file = r"C:\Users\novov\OneDrive\Рабочий стол\python"
name_file = "game_results.txt"
full_name = os.path.join(directory_file, name_file)

def print_board(board):

    print("\n  1   2   3")
    for i, row in enumerate(board):
        print(f"{i+1} {' | '.join(row)}")
        if i < 2:
            print("  -----------")

def check_win(board, player):

# Проверка по горизонтали
    for row in board:
        if all(cell == player for cell in row):
            return True
    
# Проверка по вертикали
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
            
    # Проверка по диагоналям
    if (board[0][0] == player and board[1][1] == player and board[2][2] == player) or (board[0][2] == player and board[1][1] == player and board[2][0] == player):
        return True
        
    return False

def check_draw(board):
    return all(cell != ' ' for row in board for cell in row)

def get_player_move(board, player):
    while True:
        try:
            move = input(f"Игрок {player}, ваш ход (ряд, колонка, например: 1 2): ").split()
            if len(move) != 2:
                print("Некорректный ввод. Пожалуйста, введите два числа.")
                continue

            row, col = int(move[0]) - 1, int(move[1]) - 1

            if not (0 <= row < 3 and 0 <= col < 3):
                print("Ряд и колонка должны быть от 1 до 3. Попробуйте еще раз.")
            elif board[row][col] != ' ':
                print("Эта клетка уже занята. Выберите другую.")
            else:
                return row, col
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите числа.")
        except IndexError:
            print("Некорректный ввод. Пожалуйста, введите два числа.")

def save_game_result(result):
    try:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(full_name, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {result}\n")
    except IOError as e:
        print(f"Ошибка при записи результата в файл: {e}")

def play_game():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'
    game_over = False

    print("Начинаем игру в Крестики-Нолики!")

    while not game_over:
        print_board(board)
        row, col = get_player_move(board, current_player)
        board[row][col] = current_player

        if check_win(board, current_player):
            print_board(board)
            print(f"Поздравляем! Игрок {current_player} выиграл!")
            save_game_result(f"Победитель: Игрок {current_player}")
            game_over = True
        elif check_draw(board):
            print_board(board)
            print("Игра закончилась ничьей!")
            save_game_result("Ничья")
            game_over = True
        else:
            current_player = 'O' if current_player == 'X' else 'X'
    
    # Спросить, хочет ли игрок сыграть еще раз
    play_again = input("Хотите сыграть еще раз? (да/нет): ").lower()
    if play_again == 'да':
        play_game()
    else:
        print("Спасибо за игру!")

# Запуск игры 
if __name__ == "__main__":
    play_game()
