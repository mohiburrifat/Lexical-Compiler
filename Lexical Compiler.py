import tkinter as tk
from tkinter import scrolledtext, messagebox

# =========================================
# TOKEN DEFINITIONS
# =========================================

KEYWORDS = {
    "int", "float", "if", "else",
    "while", "return"
}

OPERATORS = {
    "+", "-", "*", "/", "=",
    "==", "!=", "<", ">",
    "<=", ">="
}

DELIMITERS = {
    "(", ")", "{", "}",
    "[", "]", ",", ";", ":"
}

# =========================================
# LEXICAL ANALYZER FUNCTION
# =========================================

def lexical_analyzer(code):

    tokens = []

    i = 0
    length = len(code)

    while i < length:

        char = code[i]

        # ---------------------------------
        # IGNORE WHITESPACE
        # ---------------------------------
        if char.isspace():
            i += 1
            continue

        # ---------------------------------
        # HANDLE SINGLE LINE COMMENTS
        # ---------------------------------
        if char == '/' and i + 1 < length and code[i + 1] == '/':

            while i < length and code[i] != '\n':
                i += 1

            continue

        # ---------------------------------
        # IDENTIFIER / KEYWORD
        # ---------------------------------
        if char.isalpha() or char == '_':

            start = i

            while i < length and (
                code[i].isalnum() or code[i] == '_'
            ):
                i += 1

            lexeme = code[start:i]

            if lexeme in KEYWORDS:
                tokens.append(f"<KEYWORD, {lexeme}>")
            else:
                tokens.append(f"<IDENTIFIER, {lexeme}>")

            continue

        # ---------------------------------
        # NUMBER
        # ---------------------------------
        if char.isdigit():

            start = i
            has_dot = False

            while i < length and (
                code[i].isdigit() or code[i] == '.'
            ):

                if code[i] == '.':
                    if has_dot:
                        break
                    has_dot = True

                i += 1

            lexeme = code[start:i]

            tokens.append(f"<NUMBER, {lexeme}>")
            continue

        # ---------------------------------
        # STRING
        # ---------------------------------
        if char == '"':

            start = i
            i += 1

            while i < length and code[i] != '"':
                i += 1

            if i < length:
                i += 1
                lexeme = code[start:i]
                tokens.append(f"<STRING, {lexeme}>")
            else:
                tokens.append("ERROR: Unterminated String")

            continue

        # ---------------------------------
        # TWO CHARACTER OPERATORS
        # ---------------------------------
        if i + 1 < length:

            two_char = code[i:i + 2]

            if two_char in OPERATORS:
                tokens.append(f"<OPERATOR, {two_char}>")
                i += 2
                continue

        # ---------------------------------
        # SINGLE CHARACTER OPERATORS
        # ---------------------------------
        if char in OPERATORS:
            tokens.append(f"<OPERATOR, {char}>")
            i += 1
            continue

        # ---------------------------------
        # DELIMITERS
        # ---------------------------------
        if char in DELIMITERS:
            tokens.append(f"<DELIMITER, {char}>")
            i += 1
            continue

        # ---------------------------------
        # ERROR HANDLING
        # ---------------------------------
        tokens.append(f"ERROR: Unrecognized character '{char}'")
        i += 1

    return tokens

# =========================================
# GUI FUNCTIONS
# =========================================

def compile_code():

    source_code = input_text.get("1.0", tk.END)

    if not source_code.strip():
        messagebox.showwarning(
            "Warning",
            "Please enter source code."
        )
        return

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)

    tokens = lexical_analyzer(source_code)

    output_text.insert(tk.END, "========== COMPILER OUTPUT ==========\n\n")

    for token in tokens:
        output_text.insert(tk.END, token + "\n")

    output_text.insert(
        tk.END,
        "\n========== COMPILATION FINISHED =========="
    )

    output_text.config(state="disabled")


def clear_all():

    input_text.delete("1.0", tk.END)

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.config(state="disabled")

# =========================================
# MAIN WINDOW
# =========================================

root = tk.Tk()

root.title("Lexical Analyzer Compiler")
root.geometry("1400x850")
root.minsize(1200, 800)

root.configure(bg="#0f172a")

# =========================================
# HEADER SECTION
# =========================================

header = tk.Label(
    root,
    text="Lexical Analyzer Compiler",
    font=("Helvetica", 30, "bold"),
    bg="#0f172a",
    fg="white"
)

header.pack(pady=10)

subtitle = tk.Label(
    root,
    text="Compiler Design",
    font=("Arial", 14),
    bg="#0f172a",
    fg="#94a3b8"
)

subtitle.pack()

# =========================================
# PROJECT CREDIT
# =========================================

credit = tk.Label(
    root,
    text="Project by Mohibur Rahman Rifat and Marzia Rinti",
    font=("Arial", 12, "italic"),
    bg="#0f172a",
    fg="#facc15"
)

credit.pack(pady=8)

# =========================================
# MAIN FRAME
# =========================================

main_frame = tk.Frame(root, bg="#0f172a")
main_frame.pack(fill="both", expand=True, padx=20, pady=10)

# =========================================
# INPUT SECTION
# =========================================

input_label = tk.Label(
    main_frame,
    text="INPUT",
    font=("Arial", 18, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)

input_label.grid(row=0, column=0, sticky="w", pady=10)

input_text = scrolledtext.ScrolledText(
    main_frame,
    width=65,
    height=22,
    font=("Consolas", 13),
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    relief="flat",
    padx=10,
    pady=10
)

input_text.grid(row=1, column=0, padx=10)

# =========================================
# OUTPUT SECTION
# =========================================

output_label = tk.Label(
    main_frame,
    text="OUTPUT",
    font=("Arial", 18, "bold"),
    bg="#0f172a",
    fg="#22c55e"
)

output_label.grid(row=0, column=1, sticky="w", pady=10)

output_text = scrolledtext.ScrolledText(
    main_frame,
    width=65,
    height=22,
    font=("Consolas", 13),
    bg="#111827",
    fg="#22c55e",
    relief="flat",
    padx=10,
    pady=10
)

output_text.grid(row=1, column=1, padx=10)
output_text.config(state="disabled")

# =========================================
# BUTTON FRAME
# =========================================

button_frame = tk.Frame(root, bg="#0f172a")
button_frame.pack(pady=20)

# =========================================
# COMPILE BUTTON
# =========================================

compile_btn = tk.Button(
    button_frame,
    text="COMPILE",
    command=compile_code,
    font=("Arial", 14, "bold"),
    bg="#22c55e",
    fg="white",
    activebackground="#16a34a",
    activeforeground="white",
    relief="flat",
    padx=40,
    pady=15,
    cursor="hand2"
)

compile_btn.grid(row=0, column=0, padx=20)

# =========================================
# CLEAR BUTTON
# =========================================

clear_btn = tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_all,
    font=("Arial", 14, "bold"),
    bg="#ef4444",
    fg="white",
    activebackground="#dc2626",
    activeforeground="white",
    relief="flat",
    padx=40,
    pady=15,
    cursor="hand2"
)

clear_btn.grid(row=0, column=1, padx=20)

# =========================================
# SAMPLE CODE
# =========================================

sample_code = '''int x = 10;
float y = 3.14;

if(x >= 5){
    return "hello";
}

// This is a comment

z @ 20;
'''

input_text.insert(tk.END, sample_code)

# =========================================
# FOOTER
# =========================================

footer = tk.Label(
    root,
    text="CSC 437 - Compiler Design Project",
    font=("Arial", 11),
    bg="#0f172a",
    fg="#64748b"
)

footer.pack(pady=10)

# =========================================
# RUN APPLICATION
# =========================================

root.mainloop()