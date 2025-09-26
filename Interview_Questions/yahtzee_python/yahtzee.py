import random
from collections import Counter
import streamlit as st

# -------------------------------
# Yahtzee constants & helpers
# -------------------------------
CATEGORIES = [
    "Ones", "Twos", "Threes", "Fours", "Fives", "Sixes",
    "Three of a Kind", "Four of a Kind", "Full House",
    "Four of a Kind",  # keep order consistent; we will dedupe display below
    "Small Straight", "Large Straight", "Yahtzee", "Chance"
]
# remove accidental duplicate in list above if present
CATEGORIES = [
    "Ones", "Twos", "Threes", "Fours", "Fives", "Sixes",
    "Three of a Kind", "Four of a Kind", "Full House",
    "Small Straight", "Large Straight", "Yahtzee", "Chance"
]

UPPER = {"Ones":1, "Twos":2, "Threes":3, "Fours":4, "Fives":5, "Sixes":6}

def roll_all():
    return [random.randint(1, 6) for _ in range(5)]

def roll_selected(dice, holds):
    return [d if i in holds else random.randint(1, 6) for i, d in enumerate(dice)]

def is_small_straight(dice):
    s = set(dice)
    return ({1,2,3,4} <= s) or ({2,3,4,5} <= s) or ({3,4,5,6} <= s)

def is_large_straight(dice):
    s = set(dice)
    return s == {1,2,3,4,5} or s == {2,3,4,5,6}

def score_upper(dice, face):
    return sum(d for d in dice if d == face)

def score_category(dice, category):
    counts = Counter(dice)
    mx = max(counts.values())
    total = sum(dice)

    if category in UPPER:
        return score_upper(dice, UPPER[category])
    if category == "Three of a Kind":
        return total if mx >= 3 else 0
    if category == "Four of a Kind":
        return total if mx >= 4 else 0
    if category == "Full House":
        return 25 if sorted(counts.values()) == [2,3] else 0
    if category == "Small Straight":
        return 30 if is_small_straight(dice) else 0
    if category == "Large Straight":
        return 40 if is_large_straight(dice) else 0
    if category == "Yahtzee":
        return 50 if mx == 5 else 0
    if category == "Chance":
        return total
    return 0

def score_totals(card):
    upper_total = sum(v for k,v in card.items() if k in UPPER and v is not None)
    lower_total = sum(v for k,v in card.items() if k not in UPPER and v is not None)
    bonus = 35 if upper_total >= 63 else 0
    grand = upper_total + bonus + lower_total
    return upper_total, lower_total, bonus, grand

# -------------------------------
# Streamlit state initialization
# -------------------------------
def init_state():
    st.session_state.turn = 1
    st.session_state.rolls_left = 3
    st.session_state.dice = roll_all()
    st.session_state.holds = set()
    st.session_state.scorecard = {cat: None for cat in CATEGORIES}
    st.session_state.available = CATEGORIES.copy()
    st.session_state.phase = "rolling"  # "rolling" or "scoring" or "done"

if "turn" not in st.session_state:
    init_state()

# -------------------------------
# UI
# -------------------------------
st.set_page_config(page_title="Yahtzee on Streamlit", page_icon="🎲", layout="centered")
st.title("🎲 Yahtzee")
st.caption("Up to 3 rolls per turn. Click dice to **hold/unhold**, then roll or score.")

# Top bar: game info and controls
colL, colM, colR = st.columns([1,1,1])
with colL:
    st.metric("Turn", f"{st.session_state.turn}/13")
with colM:
    st.metric("Rolls left", st.session_state.rolls_left)
with colR:
    if st.button("🔄 New Game", use_container_width=True):
        init_state()
        st.experimental_rerun()

st.divider()

# -------------------------------
# Dice row with hold toggles
# -------------------------------
st.subheader("Your Dice")
dice_cols = st.columns(5)

def toggle_hold(i):
    if i in st.session_state.holds:
        st.session_state.holds.remove(i)
    else:
        st.session_state.holds.add(i)

for i, c in enumerate(dice_cols):
    with c:
        held = i in st.session_state.holds
        # A simple big button showing the die value; click to toggle hold
        if st.button(f"{'🔒' if held else '⚪️'} {st.session_state.dice[i]}", key=f"die_{i}", use_container_width=True):
            toggle_hold(i)

# Roll & Score buttons
roll_col, score_col = st.columns([1,1])

def do_roll():
    if st.session_state.rolls_left <= 0 or st.session_state.phase != "rolling":
        return
    # deduct one roll and roll non-held dice
    st.session_state.rolls_left -= 1
    st.session_state.dice = roll_selected(st.session_state.dice, st.session_state.holds)
    # auto-switch to scoring when no rolls left
    if st.session_state.rolls_left == 0:
        st.session_state.phase = "scoring"

with roll_col:
    disabled = st.session_state.rolls_left <= 0 or st.session_state.phase != "rolling"
    st.button("🎲 Roll", type="primary", disabled=disabled, use_container_width=True, on_click=do_roll)

with score_col:
    # Allow user to jump to scoring at any time
    def go_score():
        st.session_state.phase = "scoring"
    st.button("✅ Score this roll", disabled=(st.session_state.phase == "scoring"), use_container_width=True, on_click=go_score)

st.divider()

# -------------------------------
# Category pick & scoring
# -------------------------------
if st.session_state.phase == "scoring":
    st.subheader("Pick a Category")
    # show live preview scores for each available category
    preview = {
        cat: score_category(st.session_state.dice, cat) for cat in st.session_state.available
    }
    # pick
    cat = st.selectbox("Available categories:", options=sorted(st.session_state.available), format_func=lambda x: f"{x}  — would score {preview[x]}")

    def apply_score():
        chosen = st.session_state.chosen_category
        pts = score_category(st.session_state.dice, chosen)
        st.session_state.scorecard[chosen] = pts
        st.session_state.available.remove(chosen)

        # advance turn or finish
        if st.session_state.turn >= 13:
            st.session_state.phase = "done"
        else:
            st.session_state.turn += 1
            st.session_state.rolls_left = 3
            st.session_state.dice = roll_all()
            st.session_state.holds = set()
            st.session_state.phase = "rolling"

    st.session_state.chosen_category = cat

    c1, c2 = st.columns([1,3])
    with c1:
        st.write(f"**Selected:** {cat}")
        st.write(f"**Score now:** {preview[cat]}")
        st.button("💾 Save Score", type="primary", on_click=apply_score)
    with c2:
        st.info("Tip: If you’re out of good fits, it’s okay to ‘zero’ a category (you’ll get 0).")

# -------------------------------
# Scorecard
# -------------------------------
st.subheader("Scorecard")
upper_total, lower_total, bonus, grand = score_totals(st.session_state.scorecard)

upper_cols = st.columns(3)
with upper_cols[0]:
    st.metric("Upper subtotal", upper_total)
with upper_cols[1]:
    st.metric("Upper bonus", bonus)
with upper_cols[2]:
    st.metric("Lower total", lower_total)
st.metric("Grand Total", grand)

# Show detailed table
def score_row(cat):
    val = st.session_state.scorecard[cat]
    if val is None:
        return "-"
    return val

st.write("### Details")
grid = []
for cat in CATEGORIES:
    grid.append({"Category": cat, "Score": score_row(cat)})
st.dataframe(grid, hide_index=True, use_container_width=True)

if st.session_state.phase == "done":
    st.success(f"🎉 Game over! Final score: {grand}")
    st.write("Start a **New Game** above to play again.")
