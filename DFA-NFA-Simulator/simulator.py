def simulate_nfa(nfa, string):
    current_state = nfa.start_state

    for char in string:
        key = (current_state, char)

        if key not in nfa.transitions:
            return False

        current_state = list(nfa.transitions[key])[0]

    return current_state == nfa.accept_state