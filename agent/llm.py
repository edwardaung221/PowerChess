
import random

class LocalLLM:
    def __init__(self, model_path: str):
        self.model_path = model_path

    def generate(self, prompt: str) -> str:
        # Extract persona from the prompt just for simulation
        if "napoleon" in prompt.lower():
            return f"Law 34: Be royal in your own fashion. Dominate the board like a battlefield. [Napoleon mode]"
        elif "machiavelli" in prompt.lower():
            return f"Law 3: Conceal your intentions. Sacrifice today for control tomorrow. [Machiavelli mode]"
        elif "ceo" in prompt.lower():
            return f"Law 40: Despise the free lunch. Every move is ROI. [CEO mode]"
        else:  # coach
            return f"Law 10: Infection: Avoid the unhappy and unlucky. Train harder, no excuses. [Coach mode]"
