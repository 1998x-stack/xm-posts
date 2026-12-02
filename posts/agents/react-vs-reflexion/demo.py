"""Deterministic toy illustrating inner ReAct steps and outer Reflexion trials.
No model inference or benchmark replication. Python 3.9+, standard library.
"""
from dataclasses import dataclass

LESSON = "If a key does not fit the door, inspect the painting for another lock."

@dataclass
class Room:
    key: bool = False
    investigated: bool = False
    code: bool = False
    escaped: bool = False

    def step(self, action: str) -> str:
        if action == "open_drawer":
            self.key = True
            return "Found a small key"
        if action == "try_door":
            return "The key does not fit the keypad door"
        if action == "inspect_painting":
            self.investigated = True
            return "Found a hidden keyhole behind the painting"
        if action == "unlock_frame":
            if self.key and self.investigated:
                self.code = True
                return "Painting opened: the code is 4826"
            return "Cannot open frame yet"
        if action == "enter_4826":
            if self.code:
                self.escaped = True
                return "Door opened; success"
            return "No verified code yet"
        raise ValueError(action)

def run_trial(actions: list[str]) -> tuple[bool, list[tuple[str, str]]]:
    room = Room()
    trajectory = []
    for action in actions:
        observation = room.step(action)
        trajectory.append((action, observation))
        if room.escaped:
            break
    return room.escaped, trajectory

def react_demo():
    return run_trial(["open_drawer", "try_door", "inspect_painting",
                      "unlock_frame", "enter_4826"])

def reflexion_demo(memory_enabled: bool = True):
    trial_1 = run_trial(["open_drawer", "try_door", "try_door", "try_door"])
    feedback = {"success": trial_1[0], "reason": "Repeated door attempts"}
    memory = [LESSON] if not feedback["success"] else []
    actions = (["open_drawer", "inspect_painting", "unlock_frame", "enter_4826"]
               if memory_enabled and memory else
               ["open_drawer", "try_door", "try_door", "try_door"])
    trial_2 = run_trial(actions)
    return {"trial_1": trial_1, "feedback": feedback, "memory": memory,
            "memory_read": bool(memory_enabled and memory), "trial_2": trial_2}

if __name__ == "__main__":
    print("ReAct one trial succeeds:", react_demo()[0])
    for enabled in (True, False):
        print("Reflexion trial 2, memory =", enabled,
              "success =", reflexion_demo(enabled)["trial_2"][0])
