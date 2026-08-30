def calculate_payments(players):
    winner = []
    losers = []
    payments = []
    for player in players:
        balance = player[2] - player[1]
        if balance > 0:
            winner.append({
                'name': player[0],
                'amount': balance
            })
        elif balance < 0:
            losers.append({
                'name': player[0],
                'amount': balance
            })
    winner.sort(key=lambda player: player['amount'], reverse=True)
    losers.sort(key=lambda player: player['amount'])
    print('\nPayments:')
    winner_index = 0
    loser_index = 0
    while winner_index < len(winner) and loser_index < len(losers):
        winner_player = winner[winner_index]
        loser_player = losers[loser_index]
        payment_amount = min(winner_player['amount'], -loser_player['amount'])
        print(f"{loser_player['name']} pays {winner_player['name']} ${payment_amount:.2f}")
        payments.append(
            (loser_player["name"], winner_player["name"], payment_amount)
        )
        winner_player['amount'] -= payment_amount
        loser_player['amount'] += payment_amount
        if winner_player['amount'] == 0:
            winner_index += 1
        if loser_player['amount'] == 0:
            loser_index += 1
    return payments