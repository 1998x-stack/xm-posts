from demo import Room, react_demo, reflexion_demo, run_trial

def test_react_adapts_within_trial():
    passed, trace = react_demo()
    assert passed
    assert trace[1] == ("try_door", "The key does not fit the keypad door")
    assert trace[-1][1] == "Door opened; success"

def test_memory_enables_second_trial_success():
    run = reflexion_demo(True)
    assert not run["trial_1"][0]
    assert run["trial_2"][0]
    assert run["memory_read"]
    assert run["trial_2"][1][1][0] == "inspect_painting"

def test_without_memory_second_trial_repeats_failure():
    run = reflexion_demo(False)
    assert not run["trial_2"][0]
    assert not run["memory_read"]
    assert run["trial_1"][1] == run["trial_2"][1]

def test_fresh_environment_between_trials():
    assert run_trial(["open_drawer", "inspect_painting", "unlock_frame", "enter_4826"])[0]
    assert not run_trial(["enter_4826"])[0]
    assert not Room().escaped
