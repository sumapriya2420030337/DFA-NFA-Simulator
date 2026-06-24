from regex_to_nfa import regex_to_nfa
from nfa_to_dfa import nfa_to_dfa
from minimize_dfa import minimize_dfa


def validate_regex(regex):
    allowed = set(
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789|*()"
    )

    for ch in regex:
        if ch not in allowed:
            return False

    return True


while True:
    print("\n====== DFA/NFA Simulator ======")
    print("1. Generate NFA")
    print("2. Generate DFA")
    print("3. Minimize DFA")
    print("4. Test String")
    print("5. Exit")

    choice = input("\nEnter choice: ").strip()

    if choice in ["1", "2", "3", "4"]:

        regex = input("Enter regex: ").strip()

        if not validate_regex(regex):
            print("\n❌ Invalid Regex")
            continue

        nfa = regex_to_nfa(regex)
        dfa = nfa_to_dfa(nfa)
        min_dfa = minimize_dfa(dfa)

    if choice == "1":
        nfa.display()

    elif choice == "2":
        dfa.display()

    elif choice == "3":
        min_dfa.display()

    elif choice == "4":

        test_string = input("Enter string to test: ").strip()

        current_state = min_dfa.start_state
        accepted = True

        for char in test_string:

            key = (current_state, char)

            if key in min_dfa.transitions:
                current_state = min_dfa.transitions[key]
            else:
                accepted = False
                break

        if accepted and current_state in min_dfa.accept_states:
            print(
                f"\n✅ Accepted: '{test_string}' matches the regex '{regex}'"
            )
        else:
            print(
                f"\n❌ Rejected: '{test_string}' does not match the regex '{regex}'"
            )

    elif choice == "5":
        print("\nExiting DFA/NFA Simulator...")
        break

    else:
        print("\n❌ Invalid Choice")