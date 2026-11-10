from collections import deque


class Node:
    """Een node in de search tree: een state plus zijn acties."""

    def __init__(self, state: tuple, parent: "Node | None" = None) -> None:
        self.state = state
        self.actions: list[Node] = []
        self.parent = parent

    def add_action(self, action: "Node") -> None:
        self.actions.append(action)


def reconstruct_pad(node: Node) -> list[str]:
    """Bouw het gevonden pad op via de parent-verwijzingen."""
    pad: list = []
    while node is not None:
        pad.append(node.state)
        node = node.parent
    return list(reversed(pad))


class WaterJugState:
    def __init__(self, jug8, jug5, jug3):
        self.jug8 = jug8
        self.jug5 = jug5
        self.jug3 = jug3
        self.parent = None

    def __eq__(self, other):
        # deze krijg je cadeau, zodat python kan checken of twee states hetzelfde zijn
        return (
            self.jug8 == other.jug8
            and self.jug5 == other.jug5
            and self.jug3 == other.jug3
        )

    def __hash__(self):
        return hash((self.jug8, self.jug5, self.jug3))

    def is_valid_state(self, new_state):
        a1, a2, a3 = new_state[0], new_state[1], new_state[2]
        if a1 not in range(9):
            return False
        if a2 not in range(6):
            return False
        if a3 not in range(4):
            return False
        return True

    def get_next_states(self, current_state):
        next_states = []

        # Mogelijke acties: vul jug8, vul jug5, vul jug3,  leeg jug8, leeg jug5, leeg jug3, elke mogelijk combinatie van giet van pot x naar pot y
        actions = [
            (8, 0, 0),
            (0, 5, 0),
            (0, 0, 3),
            (-8, 0, 0),
            (0, -5, 0),
            (0, 0, -3),
            (-5, 5, 0),
            (-3, 0, 3),
            (5, -5, 0),
            (0, -3, 3),
            (3, 0, -3),
            (0, 3, -3),
        ]
        # HINT: als je overgiet van de bijvoorbeeld jug5 naar jug8, dan heb je in jug8 (8 - self.jug8) liter plaats,
        # en in jug5 heb je (self.jug5) liter water zitten. Het kleinste getal van die 2, kan je effectief overgieten zonder morsen.
        for j8, j5, j3 in actions:
            new_state = (
                current_state[0] + j8,
                current_state[1] + j5,
                current_state[2] + j3,
            )
            # next_states.append(new_state)
            if self.is_valid_state(new_state):
                next_states.append(new_state)
        # print(next_states)
        return next_states

    def find_solution(self):
        init_node = Node((self.jug8, self.jug5, self.jug3))
        goal = (4, 4, 0)

        frontier = deque([init_node])
        explored: set = set()

        while frontier:
            # print(frontier)
            node = frontier.popleft()
            if node.state == goal:
                return reconstruct_pad(node)
            explored.add(node.state)
            node.actions = [Node(ns) for ns in self.get_next_states(node.state)]
            # print(node.actions)
            for action in node.actions:
                if action.state not in explored:
                    if action.parent is None:
                        action.parent = node
                    frontier.append(action)
        return None


if __name__ == "__main__":
    initial_state = WaterJugState(8, 5, 0)
    print(initial_state.get_next_states((8, 5, 0)))
    solution = initial_state.find_solution()
    if solution:
        print("Oplossing gevonden:")
        # print opeenvolgende stappen van de oplossing
    else:
        print("Geen oplossing gevonden.")
        print(solution)

# mijn is_valid werkt niet als geplaand
