from tarn.schedule import Window, overlaps, shifts_needed, utilisation


def test_same_berth_overlap():
    assert overlaps(Window("B1", 0, 60), Window("B1", 30, 60))


def test_different_berths_never_overlap():
    assert not overlaps(Window("B1", 0, 60), Window("B2", 30, 60))


def test_touching_windows_do_not_overlap():
    assert not overlaps(Window("B1", 0, 60), Window("B1", 60, 60))


def test_shifts_round_up():
    assert shifts_needed(481) == 2


def test_no_shifts_for_nothing():
    assert shifts_needed(0) == 0


def test_utilisation():
    assert utilisation([Window("B1", 0, 60), Window("B1", 60, 60)]) == 100.0
