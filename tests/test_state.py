from engine.state import State, apply_operator

def test_illegal_moves_are_rejected():
    assert apply_operator(3, 100, "-") is None   # negative
    assert apply_operator(50, 50, "-") is None   # zero
    assert apply_operator(100, 3, "/") is None   # remainder
    assert apply_operator(100, 0, "/") is None   # divide by zero

def test_move_count():
    state = State.start([25, 6, 3])
    assert len(list(state.successors())) == 10

def test_larger_number_goes_first():
    children = list(State.start([3, 100]).successors())
    assert [c.numbers for c in children] == [(103,), (97,), (300,)]

def test_duplicate_numbers_can_combine():
    children = list(State.start([25, 25]).successors())
    assert [c.numbers for c in children] == [(50,), (625,), (1,)]

def test_expression_and_steps():
    state = State.start([25, 6, 3]).apply(0, 1, "*")
    state = state.apply(1, 0, "+")
    assert state.expressions == ("((25 * 6) + 3)",)
    assert state.steps == ("25 * 6 = 150", "150 + 3 = 153")

def test_original_state_is_unchanged():
    state = State.start([25, 6])
    state.apply(0, 1, "+")
    assert state.numbers == (25, 6)
def test_multiply_and_divide_by_one_are_pruned():
    children = list(State.start([5, 1]).successors())
    assert [c.numbers for c in children] == [(6,), (4,)]

def test_key_ignores_order():
    assert State.start([3, 25, 6]).key() == State.start([6, 3, 25]).key()