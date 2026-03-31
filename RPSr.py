import streamlit as st
import random

# --- CONFIGURATION ---
st.set_page_config(page_title="RPS Pro", layout="centered")
TARGET_SCORE = 3 

# --- SESSION STATE (Memory) ---
if 'player_score' not in st.session_state:
    st.session_state.player_score = 0
if 'computer_score' not in st.session_state:
    st.session_state.computer_score = 0
if 'game_over' not in st.session_state:
    st.session_state.game_over = False

# --- YOUR LOGIC ---
def get_choices(player_input):
    options = ["rock", "paper", "scissor"]
    computer_choice = random.choice(options)
    return {"player": player_input, "computer": computer_choice}

def check_win(player, computer):
    if player == computer:
        return "It's a tie!"

    if player == "rock":
        if computer == "scissor":
            st.session_state.player_score += 1
            return "You win this round!"
        else:
            st.session_state.computer_score += 1
            return "Computer wins this round!"

    elif player == "paper":
        if computer == "scissor":
            st.session_state.computer_score += 1
            return "Computer wins this round!"
        else:
            st.session_state.player_score += 1
            return "You win this round!"

    elif player == "scissor":
        if computer == "paper":
            st.session_state.player_score += 1
            return "You win this round!"
        else:
            st.session_state.computer_score += 1
            return "Computer wins this round!"

# --- STYLING ---
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        height: 80px;
        font-size: 40px !important;
        border-radius: 15px;
    }
    .score-box {
        font-size: 50px;
        font-weight: bold;
        text-align: center;
        background-color: #262730;
        padding: 15px;
        border-radius: 15px;
        color: #00ffcc;
        margin-bottom: 20px;
        border: 2px solid #444;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🪨 📄 ✂️ Rock Paper Scissors")
st.write(f"**First to {TARGET_SCORE} points wins!**")

# --- PLACEHOLDER FOR SCORE ---
# We create an empty container so we can update the score AFTER the logic runs
score_placeholder = st.empty()

# --- GAMEPLAY INTERFACE ---
if not st.session_state.game_over:
    col1, col2, col3 = st.columns(3)
    user_input = None

    with col1:
        if st.button("🪨"): user_input = "rock"
    with col2:
        if st.button("📄"): user_input = "paper"
    with col3:
        if st.button("✂️"): user_input = "scissor"

    if user_input:
        # 1. Run Logic FIRST
        choices = get_choices(user_input)
        result = check_win(choices["player"], choices["computer"])
        
        # 2. Display Result Details
        st.divider()
        c1, c2 = st.columns(2)
        c1.write(f"Your Move: **{choices['player'].upper()}**")
        c2.write(f"CPU Move: **{choices['computer'].upper()}**")
        
        if "You win" in result: st.success(result)
        elif "Computer" in result: st.error(result)
        else: st.warning(result)

        # 3. Check for Match End
        if st.session_state.player_score >= TARGET_SCORE or st.session_state.computer_score >= TARGET_SCORE:
            st.session_state.game_over = True
            st.rerun()

# --- UPDATE SCOREBOARD ---
# This now runs after check_win, so the numbers will be correct!
score_placeholder.markdown(f"""
    <div class="score-box">
        {st.session_state.player_score}  —  {st.session_state.computer_score}
    </div>
    """, unsafe_allow_html=True)

# --- GAME OVER SCREEN ---
if st.session_state.game_over:
    st.divider()
    if st.session_state.player_score > st.session_state.computer_score:
        st.balloons()
        st.header("🏆 YOU WON THE MATCH!")
    else:
        st.header("🤖 COMPUTER WON THE MATCH!")
    
    if st.button("Play New Match 🔄"):
        st.session_state.player_score = 0
        st.session_state.computer_score = 0
        st.session_state.game_over = False
        st.rerun()

# Sidebar
with st.sidebar:
    if st.button("Reset Game"):
        st.session_state.player_score = 0
        st.session_state.computer_score = 0
        st.session_state.game_over = False
        st.rerun()