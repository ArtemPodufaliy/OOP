from project.counter import Counter


def test_increment_increases_value():
    counter = Counter()

    counter.increment()

    assert counter.value() == 1


def test_decrement_does_not_go_below_zero():
    counter = Counter()

    counter.decrement()

    assert counter.value() == 0


def test_reset_sets_value_to_zero():
    counter = Counter()
    counter.increment()

    counter.reset()

    assert counter.value() == 0
