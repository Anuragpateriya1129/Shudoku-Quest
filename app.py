
import streamlit as st

# Browser session mein game ka data maintain karne ke liye
st.set_page_config(
    page_title="Sudoku Quest",
    page_icon="🎮",
    layout="centered"
)

# 0 ka matlab hai empty cell
PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Is puzzle ka completed correct solution
SOLUTION = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
]


def make_new_board():
    # Har row ki copy banate hain, taaki original puzzle change na ho
    return [row.copy() for row in PUZZLE]


# Session state browser refresh / button actions ke beech game state rakhta hai
if "board" not in st.session_state:
    st.session_state.board = make_new_board()

if "message" not in st.session_state:
    st.session_state.message = ""


st.title("🎮 Sudoku Quest")

st.write("Fill the empty cells and complete the Sudoku!")

st.info(
    "Rule: Har row, har column aur har 3×3 box mein "
    "1 se 9 tak ke numbers sirf ek baar hone chahiye."
)


# User input ko board mein apply karne ke liye
def update_cell(row, col, key):
    value = st.session_state.get(key, 0)
    st.session_state.board[row][col] = int(value)


# Sudoku grid ko 9 rows aur 9 columns mein show karte hain
for row in range(9):
    columns = st.columns(9)

    for col in range(9):
        value = st.session_state.board[row][col]
        widget_key = f"cell_{row}_{col}"

        with columns[col]:

            if PUZZLE[row][col] != 0:
                # Original puzzle ke numbers locked hain
                st.text_input(
                    f"r{row}c{col}",
                    value=str(value),
                    disabled=True,
                    label_visibility="collapsed",
                    key=widget_key
                )

            else:
                # Empty cell mein player 1-9 choose kar sakta hai
                st.selectbox(
                    f"r{row}c{col}",
                    options=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                    format_func=lambda number: (
                        "" if number == 0 else str(number)
                    ),
                    key=widget_key,
                    on_change=update_cell,
                    args=(row, col, widget_key),
                    label_visibility="collapsed"
                )


# Filled cells ka progress calculate karna
filled = sum(
    1
    for row in st.session_state.board
    for number in row
    if number != 0
)

st.progress(filled / 81)

st.write(f"**Filled cells:** {filled}/81")


left, middle, right = st.columns(3)


with left:
    if st.button("Check Answer", use_container_width=True):

        if filled < 81:
            st.session_state.message = (
                "Puzzle abhi incomplete hai. Empty cells fill karo."
            )

        elif st.session_state.board == SOLUTION:
            st.session_state.message = (
                "Excellent! Sudoku complete and correct!"
            )

        else:
            st.session_state.message = (
                "Kuch numbers incorrect hain. Dobara check karo."
            )


with middle:
    if st.button("Hint", use_container_width=True):

        found = False

        for row in range(9):
            for col in range(9):

                if st.session_state.board[row][col] == 0:
                    st.session_state.board[row][col] = SOLUTION[row][col]
                    found = True
                    break

            if found:
                break

        st.session_state.message = (
            "One correct number revealed!" if found
            else "Board already complete hai."
        )

        st.rerun()


with right:
    if st.button("Reset Puzzle", use_container_width=True):

        st.session_state.board = make_new_board()
        st.session_state.message = ""

        st.rerun()


if st.session_state.message:
    st.success(st.session_state.message)


st.caption("Made with Python + Streamlit | Sudoku Quest")
