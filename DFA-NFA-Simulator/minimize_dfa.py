class MinimizedDFA:
    def __init__(self):
        self.states = set()
        self.transitions = {}
        self.start_state = None
        self.accept_states = set()

    def display(self):
        print("\n====== MINIMIZED DFA ======")

        print(f"States        : {sorted(self.states)}")
        print(f"Start State   : {self.start_state}")
        print(f"Accept States : {self.accept_states}")

        print("\nTransition Table")
        print("-" * 40)

        for (state, symbol), target in self.transitions.items():
            print(f"{state:<10} {symbol:<10} {target}")

        print("-" * 40)
        print(f"Total States      : {len(self.states)}")
        print(f"Total Transitions : {len(self.transitions)}")


def minimize_dfa(dfa):
    min_dfa = MinimizedDFA()

    min_dfa.states = dfa.states.copy()
    min_dfa.transitions = dfa.transitions.copy()
    min_dfa.start_state = dfa.start_state
    min_dfa.accept_states = dfa.accept_states.copy()

    return min_dfa