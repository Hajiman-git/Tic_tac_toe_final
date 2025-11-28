import os
import random


STATS_DIR = 'tic_tac_toe_stats'
STATS_FILE = os.path.join(STATS_DIR, 'game_statistics.txt')

if not os.path.exists(STATS_DIR):
    os.makedirs(STATS_DIR)

stats = {
    'player1_wins': 0,
    'player2_wins': 0, 
    'player_wins': 0,
    'bot_wins': 0,
    'draws_pvp': 0,
    'draws_pvb': 0,
    'total_games_pvp': 0,
    'total_games_pvb': 0
}

def load_stats():
    global stats
    try:
        if os.path.exists(STATS_FILE):
            with open(STATS_FILE, 'r', encoding='utf-8') as f:
                for line in f:
                    if ':' in line:
                        key, value = line.strip().split(':')
                        if key in stats:
                            stats[key] = int(value)
            print(f"Статистика загружена из: {STATS_FILE}")
    except Exception as e:
        print(f"Ошибка при загрузке статистики: {e}")

def save_stats():
    try:
        if not os.path.exists(STATS_DIR):
            os.makedirs(STATS_DIR)
            print(f"Создана папка для статистики: {STATS_DIR}")
        
        with open(STATS_FILE, 'w', encoding='utf-8') as f:
            for key, value in stats.items():
                f.write(f"{key}:{value}\n")
        print(f"Статистика сохранена в: {STATS_FILE}")
    except Exception as e:
        print(f"Ошибка при сохранении статистики: {e}")

def record_game_result(game_type, winner, board_size):
    if game_type == 'player_vs_player':
        stats['total_games_pvp'] += 1
        if winner == 'player1':
            stats['player1_wins'] += 1
        elif winner == 'player2':
            stats['player2_wins'] += 1
        elif winner == 'draw':
            stats['draws_pvp'] += 1
            
    elif game_type == 'player_vs_bot':
        stats['total_games_pvb'] += 1
        if winner == 'player':
            stats['player_wins'] += 1
        elif winner == 'bot':
            stats['bot_wins'] += 1
        elif winner == 'draw':
            stats['draws_pvb'] += 1
    
    save_stats()

def calculate_win_percentage(wins, total_games):
    if total_games == 0:
        return 0.0
    return round((wins / total_games) * 100, 1)

def show_file_location():
    print(f"Файл: {os.path.abspath(STATS_FILE)}")

def statistic():
    clear_console()
    print("  ")
    print("=== СТАТИСТИКА ИГРЫ ===")
    print("  ")
    
    show_file_location()
    print("  ")
    
    load_stats()
    
    print("--- ИГРОК ПРОТИВ ИГРОКА ---")
    print(f"Всего игр: {stats['total_games_pvp']}")
    if stats['total_games_pvp'] > 0:
        print(f"Побед игрока 1 (X): {stats['player1_wins']} ({calculate_win_percentage(stats['player1_wins'], stats['total_games_pvp'])}%)")
        print(f"Побед игрока 2 (O): {stats['player2_wins']} ({calculate_win_percentage(stats['player2_wins'], stats['total_games_pvp'])}%)")
        print(f"Ничьих: {stats['draws_pvp']} ({calculate_win_percentage(stats['draws_pvp'], stats['total_games_pvp'])}%)")
    else:
        print("Игры не сыграны")
    print("  ")
    
    print("--- ИГРОК ПРОТИВ БОТА ---")
    print(f"Всего игр: {stats['total_games_pvb']}")
    if stats['total_games_pvb'] > 0:
        print(f"Побед игрока: {stats['player_wins']} ({calculate_win_percentage(stats['player_wins'], stats['total_games_pvb'])}%)")
        print(f"Побед бота: {stats['bot_wins']} ({calculate_win_percentage(stats['bot_wins'], stats['total_games_pvb'])}%)")
        print(f"Ничьих: {stats['draws_pvb']} ({calculate_win_percentage(stats['draws_pvb'], stats['total_games_pvb'])}%)")
    else:
        print("Игры не сыграны")
    
    print("  ")
    input("Нажмите Enter для возврата в меню...")

def play_game():
    while True:
        try:
            clear_console()
            print("  ")
            print("=== Добро пожаловать в игру крестики-нолики ===")
            print("  ")
            print("Выбирите действие:\n1) Начать игру\n2) Посмотреть статистику\n3) Выйти из игры ")
            print("Введите номер: ")
            
            start = int(input())
            
            if start == 1:
                print("Загрузка игры...\n")
                input("Нажмите Enter для продолжения")
                game_selection()
            elif start == 2:
                print("Переход к статистеке...\n")
                input("Нажмите Enter для продолжения")
                statistic()
            elif start == 3:
                print("Программа закрыта...\n")
                input("Нажмите Enter для продолжения")
                break
            else:
                print("Ошибка: Введен не верный номер  ")
        except Exception as e: 
            print(f"АХТУНГ! Обнаружена ошибка: {e}")


def game_selection():
    while True:
        try:
            clear_console()
            print("  ")
            print("=== Выбирете режим игры ===")
            print("  ")
            print("Выбирите режим:\n1) Игра с другом\n2) Игра с ботом\n3) Вернуться в меню\n4)Закрыть программу ")
            print("Введите номер: ")
            
            selection = int(input())
            
            if selection == 1:
                print("Загрузка режима с другом...\n")
                input("Нажмите Enter для продолжения")
                start_game_player()
            elif selection == 2:
                print("Загрузка режима с ботом...\n")
                input("Нажмите Enter для продолжения")
                start_game_bot()
            elif selection == 3:
                print("Переход в меню...\n")
                input("Нажмите Enter для продолжения")
                play_game()
            elif selection == 4:
                print("Программа закрыта")
                input("Нажмите Enter для продолжения")
                break
            else:
                print("Ошибка: Введен не верный номер  ")
                
        except Exception as e:
            print(f"АХТУНГ! Обнаружена ошибка! {e}")

def start_game_player():
    while True:
        try:
            size = get_board_size()
            board = create_board(size)
            current_player = 'X'
            
            while True:
                clear_console()
                print(f"Ход игрока: {current_player}")
                print_board(board)
                
                row, col = get_player_move(board, current_player)
                board[row][col] = current_player
                
                if check_win(board, current_player):
                    clear_console()
                    print_board(board)
                    
                    if current_player == 'X':
                        print("Игрок 1 (X) победил!")
                        record_game_result('player_vs_player', 'player1', size)
                    else:
                        print("Игрок 2 (O) победил!")
                        record_game_result('player_vs_player', 'player2', size)
                    
                    input("Нажмите Enter для продолжения")
                    break
                elif is_board_full(board):
                    clear_console()
                    print_board(board)
                    
                    print("Ничья!")
                    record_game_result('player_vs_player', 'draw', size)
                    input("Нажмите Enter для продолжения")
                    break
                
                current_player = 'O' if current_player == 'X' else 'X'
            
            play_again = input("Хотите сыграть еще раз? (да/нет): ").lower()
            if play_again != 'да':
                break
                
        except Exception as e:
            print(f"АХТУНГ! Обнаружена ошибка! {e}")
  
def start_game_bot():
    while True:
        try:
            size = get_board_size()
            board = create_board(size)
            current_player = 'X'
            
            while True:
                clear_console()
                print_board(board)
                
                if current_player == 'X':
                    print("Ваш ход (X):")
                    row, col = get_player_move(board, current_player)
                    board[row][col] = current_player
                else:
                    print("Ход бота (O)...")
                    input("Нажмите Enter для продолжения")
                    row, col = get_bot_move(board)
                    board[row][col] = current_player
                    print(f"Бот поставил O на позицию ({row+1}, {col+1})")
                
                if check_win(board, current_player):
                    clear_console()
                    print_board(board)
                    
                    if current_player == 'X':
                        print("Вы победили!")
                        record_game_result('player_vs_bot', 'player', size)
                    else:
                        print("Бот победил!")
                        record_game_result('player_vs_bot', 'bot', size)
                    
                    input("Нажмите Enter для продолжения")
                    break
                elif is_board_full(board):
                    clear_console()
                    print_board(board)
                    
                    print("Ничья!")
                    record_game_result('player_vs_bot', 'draw', size)
                    input("Нажмите Enter для продолжения")
                    break
                
                current_player = 'O' if current_player == 'X' else 'X'
            
            play_again = input("Хотите сыграть еще раз? (да/нет): ").lower()
            if play_again != 'да':
                break
                
        except Exception as e:
            print(f"АХТУНГ! Обнаружена ошибка! {e}")


def get_player_move(board, player):
    size = len(board)
    
    while True:
        try:
            print(f"Игрок {player}, введите координаты хода (строка столбец):")
            move = input().split()
            
            if len(move) != 2:
                print("Ошибка: Введите две координаты через пробел")
                continue
                
            row = int(move[0]) - 1
            col = int(move[1]) - 1
            
            if 0 <= row < size and 0 <= col < size:
                if board[row][col] == '.':
                    return row, col
                else:
                    print("Эта клетка уже занята! Выберите другую.")
            else:
                print(f"Координаты должны быть в диапазоне от 1 до {size}")
                
        except ValueError:
            print("Ошибка: Введите числа для координат")
        except Exception as e:
            print(f"Ошибка: {e}")



def get_bot_move(board):
    size = len(board)
    
    center = size // 2
    if board[center][center] == '.':
        return center, center
    
    empty_cells = [(row, col) for row in range(size) for col in range(size) 
                   if board[row][col] == '.']
    
    return random.choice(empty_cells)


def check_win(board, player):
    size = len(board)
    
    for row in range(size):
        if all(board[row][col] == player for col in range(size)):
            return True
    
    for col in range(size):
        if all(board[row][col] == player for row in range(size)):
            return True
   
    if all(board[i][i] == player for i in range(size)):
        return True
    
    if all(board[i][size-1-i] == player for i in range(size)):
        return True
    
    return False


def is_board_full(board):
    for row in board:
        if '.' in row:
            return False
    return True


def get_board_size():  
    while True:
        try:
            print("  ")
            print("=== Введите размер игрового поля ===")
            print("  ")
            print("Введите обязательно\n(MIN 3 на 3)\n(MAX 9 на 9)")
            print("  ")
            size = int(input("Введите размер (число) поля (3-9): "))
            if 3 <= size <= 9:
                return size
            else:
                print("Ошибка! Введен не корректный размер игрового поля")
        except Exception as e:
             print(f"АХТУНГ! Обнаружена ошибка! {e}")
             

def create_board(size):
    return [['.' for _ in range(size)] for _ in range(size)]


def print_board(board):
    size = len(board)
        
    print("   " + " ".join(str(i + 1) for i in range(size)))
    for i in range(size):
        print(f"{i + 1:2} " + " ".join(board[i]))
     
     
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')


def main():
    play_game()

if __name__ == "__main__":
    main()