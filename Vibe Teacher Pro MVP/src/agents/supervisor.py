import os


class Supervisor:
    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self):
        """Loads the project governance rules."""
        try:
            with open("RULES.md", "r") as f:
                return f.read()
        except FileNotFoundError:
            return "No rules found."

    def route_intent(self, user_input):
        """
        Analyzes the intent and routes to the correct agent.
        (This is our starting point for the 'Brain')
        """
        prompt_lower = user_input.lower()

        if "debug" in prompt_lower or "error" in prompt_lower:
            return "ROUTE_TO_DEBUGGER"
        elif "plan" in prompt_lower or "task" in prompt_lower:
            return "ROUTE_TO_PLANNER"
        else:
            return "ROUTE_TO_TUTOR"


# Simple test to verify the logic
if __name__ == "__main__":
    supervisor = Supervisor()
    intent = supervisor.route_intent("I have a bug in my code")
    print(f"Intent detected: {intent}")