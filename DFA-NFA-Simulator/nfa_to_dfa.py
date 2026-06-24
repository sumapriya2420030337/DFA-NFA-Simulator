class DFA:
    def __init__(self):
        self.states = set()
        self.transitions = {}
        self.start_state = None
        self.accept_states = set()

    def display(self):
        print("\nDFA Details")
        print("States:", self.states)
        print("Start State:", self.start_state)
        print("Accept States:", self.accept_states)

        print("\nTransitions:")
        for (state, symbol), target in self.transitions.items():
            print(f"{state} --{symbol}--> {target}")


def nfa_to_dfa(nfa):
    dfa = DFA()

    dfa.start_state = nfa.start_state
    dfa.states.add(nfa.start_state)

    for (state, symbol), targets in nfa.transitions.items():
        target = list(targets)[0]

        dfa.states.add(target)
        dfa.transitions[(state, symbol)] = target

    dfa.accept_states.add(nfa.accept_state)

    return dfa