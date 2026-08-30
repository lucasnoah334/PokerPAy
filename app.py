import streamlit as st
from settlement import calculate_payments
from database import save_game, view_game_history, get_next_game_id, get_player_history
from datetime import datetime
if "players" not in st.session_state:
    st.session_state["players"] = []
if "rebuy_message" not in st.session_state:
    st.session_state["rebuy_message"] = None
if "cash_out_message" not in st.session_state:
    st.session_state["cash_out_message"] = None
if "game_saved" not in st.session_state:
    st.session_state["game_saved"] = False
if "game_complete" not in st.session_state:
    st.session_state["game_complete"] = False
if "chip_values" not in st.session_state:
    st.session_state["chip_values"] = {}
if "chip_setup_complete" not in st.session_state:
    st.session_state["chip_setup_complete"] = False
st.set_page_config(
    page_title="PokerPay",
    page_icon="♠",
)
st.title("♠ PokerPay")
st.subheader("Home Poker Made Simple")
st.markdown("Track buy-ins,&nbsp; Rebuys,&nbsp; Cash-Outs,&nbsp; and settle up at the end of the night.", unsafe_allow_html = True)
st.divider()
if not st.session_state.get("game_started"):
    st.header("♠ Start a Game")
    st.markdown("Set your chip values,&nbsp; add your players,&nbsp; and start tracking the game!", unsafe_allow_html = True)
    if st.button("🎲 Start game", use_container_width=True):
        st.session_state["players"] = []
        st.session_state["rebuy_message"] = None
        st.session_state["cash_out_message"] = None
        st.session_state["game_saved"] = False
        st.session_state["game_complete"] = False
        st.session_state["chip_values"] = {}
        st.session_state["chip_setup_complete"] = False
        st.session_state['game_started'] = True
        st.session_state["game_id"] = get_next_game_id()
        st.session_state["game_date"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        st.rerun()
if st.session_state.get("game_started"):
    st.header("🎲 New Game")
    st.markdown("Set up your chips,&nbsp; then add players to begin!", unsafe_allow_html = True)
    if st.button("← Back to Home"):
        if st.session_state["players"]:
            st.session_state["confirm_leave"] = True
            st.rerun()
        else:
            st.session_state["game_started"] = False
            st.rerun()
    if st.session_state.get("confirm_leave"):
        st.warning("This games has active players. Are you sure you want to leave?")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Cancel"):
                st.session_state["confirm_leave"] = False
                st.rerun()
        with col2:
            if st.button("Leave Game"):
                st.session_state["game_started"] = False
                st.session_state["players"] = []
                st.session_state["rebuy_message"] = None
                st.session_state["cash_out_message"] = None
                st.session_state["confirm_leave"] = False
                st.rerun()
if (
    st.session_state.get("game_started")
    and not st.session_state["players"]
    and not st.session_state["chip_setup_complete"]
):
    st.subheader("🎨 Chip Setup")
    with st.form("chip_setup_form", clear_on_submit=True):
        chip_color = st.text_input("Chip Color")
        chip_value = st.number_input(
            "Chip Value ($):",
            min_value = 0.0,
            step = 0.25
        )
        add_chip = st.form_submit_button("✛ Add Chip")
    if add_chip and chip_color:
        st.session_state["chip_values"][chip_color] = chip_value
        st.success(f"Added {chip_color} chip worth \\${chip_value:.2f}")
    if st.session_state["chip_values"]:
        st.write("Current Chip Values")
        for color, value in st.session_state["chip_values"].items():
            st.write(f"{color.title()}: \\${value:.2f}")
        if st.button("Continue to Add Players 🡲"):
            st.session_state["chip_setup_complete"] = True
            st.rerun()
if (
    st.session_state.get("game_started")
    and st.session_state["chip_setup_complete"]
    and not st.session_state["game_complete"]
):
    st.subheader("👥 Add Players")
    st.write("Enter each player's name and starting buy-in.")
    if st.button("🡰 Back to Chip Setup"):
        st.session_state["chip_setup_complete"] = False
        st.rerun()
    with st.form("add_player_form", clear_on_submit=True):
        player_name = st.text_input("Enter player name:")
        buy_in = st.number_input(
            "Buy-in Amount ($):",
            min_value=0.0,
            step=5.0,
        )
        add_player = st.form_submit_button("➕ Add Player")
    if add_player:
        if player_name:
            player_name = player_name.strip().title()
            existing_names = [player[0].lower() for player in st.session_state["players"]]
            if buy_in <= 0:
                st.error("Buy-In must be greater than $0.00.")
            elif player_name.lower() in existing_names:
                st.error(f"{player_name} is already in the game.")
            else:
                st.session_state["players"] = st.session_state["players"] + [(player_name, buy_in, None)]
                st.success(f"Added {player_name} with a \\${buy_in:.2f} buy-in")
if st.session_state["players"]:
    st.subheader("👥 Players in Game")
    for player in st.session_state["players"]:
        if player[2] is None:
            st.info(f"👤 {player[0]} • Buy-In: \\${player[1]:.2f} • 🟢 Active")
        else:
            st.info(f"👤 {player[0]} • Buy-In: \\${player[1]:.2f} • Cash-Out \\${player[2]:.2f} • ✅ Cashed Out")
if st.session_state["players"] and not st.session_state["game_complete"]:
        st.subheader("♻️ Rebuys")
        if st.session_state["rebuy_message"]:
            st.success(st.session_state["rebuy_message"])
        player_names = [player[0] for player in st.session_state["players"] if player[2] is None]
        if player_names:
            rebuy_player = st.selectbox(
                "Select player",
                player_names,
            )
            with st.form("rebuy_form", clear_on_submit=True):
                rebuy_amount = st.number_input(
                    "Rebuy Amount ($):",
                    min_value=0.0,
                    step=5.0,
                )
                add_rebuy = st.form_submit_button("♻️ Add Rebuy")
            if add_rebuy:
                if rebuy_amount <= 0:
                    st.error("Rebuy amount must be greater than $0.00.")
                else:
                    for i, player in enumerate(st.session_state["players"]):
                        if player[0] == rebuy_player:
                            new_total = player[1] + rebuy_amount
                            st.session_state["players"][i] = (player[0], new_total, player[2])
                            st.session_state["rebuy_message"] = f"Added \${rebuy_amount:.2f} rebuy for {player[0]}. New total buy-in: \${new_total:.2f}"
                            st.rerun()
if st.session_state['players'] and not st.session_state["game_complete"]:
    st.subheader("💰 Cash Out")
    if st.session_state["cash_out_message"]:
        st.success(st.session_state["cash_out_message"])
    player_names = [player[0] for player in st.session_state["players"] if player[2] is None]
    cash_out_submit = False
    if player_names:
        cash_out_player = st.selectbox(
            "Select player to cash out",
            player_names,
            key="cash_out_player"
        )
        cash_out_method = st.radio(
            "Cash-Out Method",
            ["Enter Amount Manually", "Count Chips"],
            horizontal = True,
        )
        if cash_out_method == "Enter Amount Manually":
            with st.form("cash_out_form", clear_on_submit=True):
                cash_out_amount = st.number_input(
                    "Cash Out Amount ($):",
                    min_value=0.0,
                    step=5.0,
                )
                cash_out_submit = st.form_submit_button("💰 Cash Out")
        else:
            cash_out_amount = 0.0
            for color, value in st.session_state["chip_values"].items():
                chip_count = st.number_input(
                    f"{color.title()} chips (\\${value:.2f})",
                    min_value = 0,
                    step = 1,
                    key = f"chip_count_{cash_out_player}_{color}",
                )
                cash_out_amount += chip_count * value
            st.write(f"Calculated Cash Out: \\${cash_out_amount:.2f}")
            cash_out_submit = st.button("💰 Cash Out")
    if cash_out_submit:
            for i, player in enumerate(st.session_state["players"]):
                if player[0] == cash_out_player:
                    st.session_state["last_cash_out_player"] = player[0]
                    st.session_state["players"][i] = (player[0], player[1], cash_out_amount)
                    st.rerun()
if st.session_state.get("undo_cash_out_message"):
    st.warning(st.session_state["undo_cash_out_message"])
    st.session_state["undo_cash_out_message"] = None
if st.session_state.get("last_cash_out_player") and not st.session_state["game_complete"]:
    if st.button("↩️ Undo Last Cash-Out"):
        last_player = st.session_state["last_cash_out_player"]
        st.session_state["undo_cash_out_message"] = (
            f"↩️ {last_player}'s cash-out was undone. {last_player} is active again."
        )
        for i, player in enumerate(st.session_state["players"]):
            if player[0] == last_player:
                st.session_state["players"][i] = (player[0], player[1], None)
                break
        st.session_state["cash_out_message"] = None
        st.session_state["last_cash_out_player"] = None
        st.rerun()
if st.session_state["players"] and all(player[2] is not None for player in st.session_state["players"]):
    total_buy_in = sum(player[1] for player in st.session_state["players"])
    total_cash_out = sum(player[2] for player in st.session_state["players"])
    if total_buy_in == total_cash_out:
        st.success("All players have cashed out. Game is settled!")
        st.header("📊 Game Summary")
        summary_col1, summary_col2, summary_col3 = st.columns(3)
        summary_col1.metric("Players", len(st.session_state["players"]))
        summary_col2.metric("Total Buy-In", f"${total_buy_in:.2f}")
        summary_col3.metric("Total Cash-Out", f"${total_cash_out:.2f}")
        if not st.session_state["game_complete"]:
            st.session_state["game_complete"] = True
            st.rerun()
        if not st.session_state["game_saved"]:
            for player in st.session_state["players"]:
                save_game(
                    st.session_state["game_id"],
                    player[0],
                    player[1],
                    player[2],
                    st.session_state["game_date"]
                )
            st.session_state["game_saved"] = True
        st.subheader("💰 Profit / Loss")
        players = st.session_state["players"]
        cols = st.columns(3)
        for i, player in enumerate(players):
            profit_loss = player[2] - player[1]
            with cols[i % 3]:
                if profit_loss > 0:
                    st.metric(
                        label = player[0],
                        value = f"+${profit_loss:.2f}"
                    )
                elif profit_loss < 0:
                    st.metric(
                        label = player[0],
                        value = f"-${-profit_loss:.2f}"
                    )
                else:
                    st.metric(
                        label = player[0],
                        value = "$0.00"
                    )
        st.subheader("💸 Who Pays Who")
        payments = calculate_payments(st.session_state["players"])
        if not payments:
                st.success("✅ No payments needed - everyone is settled.")
        for payer, receiver, amount in payments:
            st.info(f"💸 **{payer}** pays **{receiver}** **${amount:.2f}**")
        if st.button("🏠 Back to Home"):
            st.session_state["game_started"] = False
            st.session_state["players"] = []
            st.session_state["game_complete"] = False
            st.session_state["chip_values"] = {}
            st.session_state["chip_setup_complete"] = False
            st.session_state["rebuy_message"] = None
            st.session_state["cash_out_message"] = None
            st.session_state["last_cash_out_player"] = None
            st.session_state["undo_cash_out_message"] = None
            st.rerun()
    else:
        st.warning(f"Game is not settled. Total Buy-in: ${total_buy_in:.2f}, Total Cash Out: ${total_cash_out:.2f}")
if not st.session_state.get("game_started"):
    st.divider()
    st.subheader("📊 History")
    st.write("Review past games or check a player's results.")
    history_col1, history_col2 = st.columns(2)
if not st.session_state.get("game_started") and history_col1.button("📜 View Game History", use_container_width=True):
    st.session_state["show_game_history"] = True
    st.session_state["show_player_history"] = False
if not st.session_state.get("game_started") and history_col2.button("👤 View Player History", use_container_width=True):
    st.session_state["show_player_history"] = True
    st.session_state["show_game_history"] = False
if not st.session_state.get("game_started") and st.session_state.get("show_game_history"):
    history = view_game_history()
    if history:
        game_ids = sorted(set(row[0] for row in history), reverse = True)
        for game_id in game_ids:
            game_rows = [row for row in history if row[0] == game_id]
            game_date = game_rows[0][4]
            formatted_date = datetime.strptime(game_date, "%Y-%m-%d %H:%M").strftime("%b %d, %Y at %I:%M %p").replace(" at 0"," at ")
            with st.expander(f"🎮 game #{game_id} - {formatted_date}"):
                table_data = []
                for row in game_rows:
                    player_name = row[1]
                    buy_in = row[2]
                    cash_out = row[3]
                    profit_loss = cash_out - buy_in
                    table_data.append({
                        "Player": player_name,
                        "Buy-In": f"${buy_in:.2f}",
                        "Cash-Out": f"${cash_out:.2f}",
                        "Profit/Loss": f"${profit_loss:.2f}"
                    })
                st.table(table_data)
    else:
        st.info("No Completed games yet.")
if not st.session_state.get("game_started") and st.session_state.get("show_player_history"):
    player_search = st.text_input("Enter player name:")
    player_search = player_search.strip().title()
    if player_search:
        player_history = get_player_history(player_search)
        if player_history:
            games_played = len(player_history)
            total_buy_ins = sum(row[2] for row in player_history)
            total_cash_outs = sum(row[3] for row in player_history)
            total_profit_loss = total_cash_outs - total_buy_ins
            st.subheader(f"👤 {player_search} - Career Stats")
            stats_col1, stats_col2, stats_col3, stats_col4 = st.columns(4)
            stats_col1.metric("Games Played", games_played)
            stats_col2.metric("Total Buy-Ins", f"${total_buy_ins:,.2f}")
            stats_col3.metric("Total Cash-Outs", f"${total_cash_outs:,.2f}")
            stats_col4.metric(
                "All-Time Profit/Loss",
                f"+${total_profit_loss:,.2f}" if total_profit_loss >= 0 else f"-${abs(total_profit_loss):,.2f}"
            )
            st.subheader("🎮 Game History")
            player_table = []
            for row in reversed(player_history):
                game_id = row[0]
                buy_in = row[2]
                cash_out = row[3]
                game_date = row[4]
                formatted_date = datetime.strptime(game_date, "%Y-%m-%d %H:%M").strftime("%b %d, %Y at %I:%M %p").replace(" at 0", " at ")
                profit_loss = cash_out - buy_in
                player_table.append({
                    "Game": f"#{game_id}",
                    "Date": formatted_date,
                    "Buy-In": f"${buy_in:.2f}",
                    "Cash-Out": f"${cash_out:.2f}",
                    "Profit/Loss": f"+${profit_loss:,.2f}" if profit_loss > 0 else f"-${abs(profit_loss):,.2f}" if profit_loss < 0 else "$0.00"
                })
            st.table(player_table)
