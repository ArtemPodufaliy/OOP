from project.light_switch import LightSwitch


def test_new_switch_is_off():
    assert not LightSwitch().is_on()


def test_toggle_changes_state():
    switch = LightSwitch()

    switch.toggle()

    assert switch.is_on()


def test_switches_counts_toggles():
    switch = LightSwitch()
    switch.toggle()
    switch.toggle()

    assert switch.switches() == 2
