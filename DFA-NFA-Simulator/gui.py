import tkinter as tk
from tkinter import messagebox

from regex_to_nfa import regex_to_nfa
from nfa_to_dfa import nfa_to_dfa
from minimize_dfa import minimize_dfa

root = tk.Tk()
root.title("DFA NFA Simulator")
root.geometry("700x500")

# Regex Input
tk.Label(root, text="Enter Regex:").pack()

regex_entry = tk.Entry(root, width=40)
regex_entry.pack(pady=5)

# String Input
tk.Label(root, text="Enter String (for testing):").pack()

string_entry = tk.Entry(root, width=40)
string_entry.pack(pady=5)

# Output Area
output = tk.Text(root, height=18, width=80)
output.pack(pady=10)


def clear_output():
    output.delete(1.0, tk.END)


def show_nfa():
    clear_output()

    regex = regex_entry.get()

    nfa = regex_to_nfa(regex)

    output.insert(tk.END, "===== NFA =====\n\n")
    output.insert(tk.END, f"States: {nfa.states}\n")
    output.insert(tk.END, f"Start State: {nfa.start_state}\n")
    output.insert(tk.END, f"Accept State: {nfa.accept_state}\n\n")

    for (state, symbol), targets in nfa.transitions.items():
        for target in targets:
            output.insert(
                tk.END,
                f"{state} --{symbol}--> {target}\n"
            )


def show_dfa():
    clear_output()

    regex = regex_entry.get()

    nfa = regex_to_nfa(regex)
    dfa = nfa_to_dfa(nfa)

    output.insert(tk.END, "===== DFA =====\n\n")
    output.insert(tk.END, f"States: {dfa.states}\n")
    output.insert(tk.END, f"Start State: {dfa.start_state}\n")
    output.insert(tk.END, f"Accept States: {dfa.accept_states}\n\n")

    for (state, symbol), target in dfa.transitions.items():
        output.insert(
            tk.END,
            f"{state} --{symbol}--> {target}\n"
        )


def show_min_dfa():
    clear_output()

    regex = regex_entry.get()

    nfa = regex_to_nfa(regex)
    dfa = nfa_to_dfa(nfa)
    min_dfa = minimize_dfa(dfa)

    output.insert(tk.END, "===== MINIMIZED DFA =====\n\n")
    output.insert(tk.END, f"States: {min_dfa.states}\n")
    output.insert(tk.END, f"Start State: {min_dfa.start_state}\n")
    output.insert(
        tk.END,
        f"Accept States: {min_dfa.accept_states}\n\n"
    )

    for (state, symbol), target in min_dfa.transitions.items():
        output.insert(
            tk.END,
            f"{state} --{symbol}--> {target}\n"
        )


def test_string():
    clear_output()

    regex = regex_entry.get()
    test = string_entry.get()

    nfa = regex_to_nfa(regex)
    dfa = nfa_to_dfa(nfa)
    min_dfa = minimize_dfa(dfa)

    current = min_dfa.start_state
    accepted = True

    for ch in test:

        key = (current, ch)

        if key in min_dfa.transitions:
            current = min_dfa.transitions[key]
        else:
            accepted = False
            break

    if accepted and current in min_dfa.accept_states:
        output.insert(
            tk.END,
            f"ACCEPTED\n\n'{test}' matches '{regex}'"
        )
    else:
        output.insert(
            tk.END,
            f"REJECTED\n\n'{test}' does not match '{regex}'"
        )


# Buttons
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(
    frame,
    text="Generate NFA",
    command=show_nfa
).grid(row=0, column=0, padx=5)

tk.Button(
    frame,
    text="Generate DFA",
    command=show_dfa
).grid(row=0, column=1, padx=5)

tk.Button(
    frame,
    text="Minimize DFA",
    command=show_min_dfa
).grid(row=0, column=2, padx=5)

tk.Button(
    frame,
    text="Test String",
    command=test_string
).grid(row=0, column=3, padx=5)

root.mainloop()