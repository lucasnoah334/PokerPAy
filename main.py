from datetime import datetime

from settlement import calculate_payments
from chips import set_up_chip_values, calculate_chip_value
from database import save_game, view_game_history, get_next_game_id, get_player_history
def start_new_game():
    game_id = get_next_game_id()
    game_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print('Welcome to PokerPay!')
    chip_values = set_up_chip_values()
    players = []
    while True:
        player_name = input('Enter player name (or type "done" to finish): ')
        if player_name.lower() == 'done':
            break
        while True:
            try:
                buy_in = float(input(f'Enter {player_name}\'s buy-in: $'))
                if buy_in < 0:
                    print('Please enter a non-negative value.')
                    continue
                break
            except ValueError:
                print('Invalid input. Please enter a valid number.')
        player = {
            'name': player_name,
            'buy_in': buy_in    
        }
        players.append(player)
    print('\nPlayers in game:')
    for player in players:
        print(f"{player['name']} - Buy-in: ${player['buy_in']:.2f}")
    total_buy_ins = 0 
    for player in players:
        total_buy_ins += player['buy_in']
    print(f'\nTotal buy-ins: ${total_buy_ins:.2f}')
    while True:
        rebuy_name = input('\nEnter player name for rebuy (or type "done" to finish): ')
        if rebuy_name.lower() == 'done':
            break
    for player in players:
        if player['name'].lower() == rebuy_name.lower():
            while True:
                try:
                    rebuy_amount = float(input(f'Enter {player["name"]}\'s rebuy amount: $'))
                    if rebuy_amount < 0:
                        print('Please enter a non-negative value.')
                        continue
                    break
                except ValueError:
                    print('Invalid input. Please enter a valid number.')
            player['buy_in'] += rebuy_amount
            print(f"{player['name']} has rebought for ${rebuy_amount:.2f}. New total buy-in: ${player['buy_in']:.2f}")
            break
    total_buy_ins = 0
    for player in players:
        total_buy_ins += player['buy_in']
    print(f'\nTotal buy-ins: ${total_buy_ins:.2f}')
    for player in players:
        print(f"\nCalculating chip value for {player['name']}:")
        player['cash_out'] = calculate_chip_value(chip_values)
    total_cash_out = 0
    for player in players:
        total_cash_out += player['cash_out']
    print(f'\nTotal cash-out: ${total_cash_out:.2f}')
    if total_cash_out == total_buy_ins:
        print('The game is balanced.')
    else:
        print('The game is not balanced.')
        difference = total_buy_ins - total_cash_out
        if difference > 0:
            print(f'There is a shortage of ${difference:.2f}. Please recount the chips.')
        else:
            print(f'There is an extra of ${-difference:.2f}. Please recount the chips.')
    if total_cash_out == total_buy_ins:
        print('\nCash-out results: ')
        for player in players:
            print(f"{player['name']} - Chips worth: ${player['cash_out']:.2f}")
        print('\nProfit / Loss: ')
        for player in players:
            profit_loss = player['cash_out'] - player['buy_in']
            player['balance'] = profit_loss
            if profit_loss > 0:
                print(f"{player['name']} made a profit of ${profit_loss:.2f}")
            elif profit_loss < 0:
                print(f"{player['name']} incurred a loss of ${-profit_loss:.2f}")
            else:
                print(f"{player['name']} broke even.")
        calculate_payments(players)
        for player in players:
            save_game(
                game_id,
                player['name'],
                player['buy_in'],
                player['cash_out'],
                game_date
            )
while True:
    print('\n========================')
    print('       POKER PAY')
    print('========================')
    print('1. Start a new game')
    print('2. View Game History')
    print('3. View Player History')
    print('4. Exit')
    choice = input('Enter your choice: ')
    if choice == '1':
        start_new_game()
    elif choice == '2':
        games = view_game_history()
        if not games:
            print('No game history found.')
        else:
            print('\nGame History:')
            current_game_id = None
            for game in games:
                if game[0] != current_game_id:
                    print(f"\nGame #{game[0]} - Date: {game[4]}")
                    current_game_id = game[0]
                print(f"Player: {game[1]}, Buy-in: ${game[2]:.2f}, Cash-out: ${game[3]:.2f}")
                profit_loss = game[3] - game[2]
                if profit_loss > 0:
                    print(f"Profit/Loss: +${profit_loss:.2f}")
                elif profit_loss < 0:
                    print(f"Profit/Loss: -${-profit_loss:.2f}")
                else:
                    print("Profit/Loss: $0.00")
    elif choice == '3':
        player_name = input('Enter the player\'s name: ')
        games = get_player_history(player_name)
        if not games:
            print('No game history found for this player.')
        else:
            print(f'\nGame History for {player_name}:')
            current_game_id = None
            for game in games:
                if game[0] != current_game_id:
                    print(f"\nGame #{game[0]} - Date: {game[4]}")
                    current_game_id = game[0]
                print(f"Buy-in: ${game[2]:.2f}, Cash-out: ${game[3]:.2f}")
                profit_loss = game[3] - game[2]
                if profit_loss > 0:
                    print(f"Profit/Loss: +${profit_loss:.2f}")
                elif profit_loss < 0:
                    print(f"Profit/Loss: -${-profit_loss:.2f}")
                else:
                    print("Profit/Loss: $0.00")
            total_games = len(games)
            total_buy_in = sum(game[2] for game in games)
            total_cash_out = sum(game[3] for game in games)
            total_profit_loss = total_cash_out - total_buy_in
            print("\n--- Career Totals ---")
            print(f"Games Played: {total_games}")
            print(f"Total Buy-in: ${total_buy_in:.2f}")
            print(f"Total Cash-out: ${total_cash_out:.2f}")
            if total_profit_loss > 0:
                print(f"Overall Profit/Loss: +${total_profit_loss:.2f}")
            elif total_profit_loss < 0:
                print(f"Overall Profit/Loss: -${-total_profit_loss:.2f}")
            else:
                print("Overall Profit/Loss: $0.00")
    elif choice == '4':
        print('Thanks for using PokerPay. Goodbye!')
        exit()
    else:
        print('Invalid choice. Please enter 1, 2, 3, or 4.')
