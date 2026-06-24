from graphviz import Digraph


def draw_nfa(nfa):
    dot = Digraph()

    for state in nfa.states:
        if state == nfa.accept_state:
            dot.node(state, shape="doublecircle")
        else:
            dot.node(state)

    for (src, symbol), targets in nfa.transitions.items():
        for dst in targets:
            dot.edge(src, dst, label=symbol)

    dot.render("nfa_graph", view=True, format="png")