class NFA:
    def __init__(self):
        self.states = set()
        self.transitions = {}
        self.start_state = None
        self.accept_state = None

    def add_transition(self, from_state, symbol, to_state):
        if (from_state, symbol) not in self.transitions:
            self.transitions[(from_state, symbol)] = set()

        self.transitions[(from_state, symbol)].add(to_state)

    def display(self):
        print("\n========== NFA ==========")

        print(f"States        : {sorted(self.states)}")
        print(f"Start State   : {self.start_state}")
        print(f"Accept State  : {self.accept_state}")

        print("\nTransition Table")
        print("-" * 40)

        count = 0
        for (state, symbol), targets in self.transitions.items():
            for target in targets:
                print(f"{state:<10} {symbol:<10} {target}")
                count += 1

        print("-" * 40)
        print(f"Total States      : {len(self.states)}")
        print(f"Total Transitions : {count}")


def regex_to_nfa(regex):
    nfa = NFA()

    state_count = 0
    start = f"q{state_count}"

    nfa.start_state = start
    nfa.states.add(start)

    previous = start

    for char in regex:
        state_count += 1
        current = f"q{state_count}"

        nfa.states.add(current)
        nfa.add_transition(previous, char, current)

        previous = current

    nfa.accept_state = previous

    return nfa