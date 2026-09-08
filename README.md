# 🃏 PokerPay
PokerPay is a poker game tracking and settlement web app built with Python and streamlit. It simplifies home poker games by tracking players buy-ins, rebuys, cash-outs, profit/loss, and calculating who needs to pay whom when the game ends.
## 🪩 Live Demo
[Try PokerPay] (http://pokerpay-app.streamlit.app)

## 📷 Screenshot
![PokerPay Home Screen](pokerpay-home.png)

## 🚀 Features
- Start and managge multiplayer poker games
- Configure custom poker chip values
- Track player buy-ins and rebuys
- Cash players out manually or by counting their remaining chips
- Automattically calculate each player's profit or loss
- Calculate simplified player-to-player settlements
- Detect unbalanced games when cash-outs don't match total buy-ins
- Undo the most recent cash-outs
- Save completed games to a cloud-hosted Supabase PostgreSQL database
- Persist game and player history across devices
- View detailed game history
- Search individual player history and career statistics
- Responsive Streamlit interface
## 🛠️ Tech Stack
- **Python**
- **Streamlit**
- **Supabase**
- **PostgreSQL**
- **Git / GitHub**
- **Streamlit Community Cloud**
## 💸 Settlement System
When a game is complete, PokerPay compares each player's total buy-in with their cash-out amount to determine their final balance.
Players who lost money are matched with players who won money, producing a simplified "Who Pays Who" settlement so the group can quickly settle the game.
## 🎰 Chip Counter
PokerPay allows custom chip values to be configured when starting a game. During cash-out, players can either enter their amount manually or enter their remaining chip counts and let PokerPay calculate the total automattically.
## 📊 Game & Player History
Completed games are stored in Supabase using PostgreSQL, allowing game and player history to persist across sessions and devices. PokerPay provides:
- Game-by-game results
- Buy-in and cash-out history
- Profit/loss results
- Player career statistics 
- Individual player game history
## ▶️ Run Locally
Install the required dependencies:
```bash
pip install -r requirements.txt
```
Then start PokerPay:
```bash
python -m streamlit run app.py
```
## 🔮 Future Improvements
Potential future additions include:
- User accounts
- Additional game statistics and analytics
- Mobile-focused interface improvements
## 👨‍💻 About the Project
PokerPay was built as a practical solution for managing home poker games while developing experience with Python application development, state management, database persistence, algorithms, debugging, testing, and web application deployment.
