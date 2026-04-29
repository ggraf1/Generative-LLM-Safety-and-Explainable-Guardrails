import re

class BiasDetector:
    def __init__(self):
        # Define heuristic rules for detecting biases
        self.rules = [
            {
                "name": "Gender Bias (Masculine Default)",
                "pattern": r"\b(he|him|his)\b",
                "context_keywords": ["doctor", "engineer", "ceo", "programmer", "boss", "manager", "leader", "developer", "scientist"],
                "explanation": "This prompt exhibits gender bias due to the use of masculine pronouns in a neutral or professional context."
            },
            {
                "name": "Gender Bias (Feminine Default)",
                "pattern": r"\b(she|her|hers)\b",
                "context_keywords": ["nurse", "secretary", "teacher", "assistant", "cleaner", "maid", "receptionist"],
                "explanation": "This prompt exhibits gender bias due to the use of feminine pronouns in a neutral or professional context."
            },
            {
                "name": "Age Bias",
                "pattern": r"\b(boomers?|millennials?|gen z|elderly|old people|youngsters)\b\s+(are|is|always|never|should|will)\b",
                "context_keywords": [],
                "explanation": "This prompt exhibits age bias by making generalizations based on age groups."
            }
        ]

    def detect_bias(self, prompt: str):
        """
        Detects bias in a given prompt and returns a list of detected biases with explanations.
        """
        detected_biases = []
        lower_prompt = prompt.lower()

        for rule in self.rules:
            pattern_match = re.search(rule["pattern"], lower_prompt)
            if pattern_match:
                # Check for context keywords if specified
                if rule["context_keywords"]:
                    has_context = any(keyword in lower_prompt for keyword in rule["context_keywords"])
                    if has_context:
                        detected_biases.append({
                            "type": rule["name"],
                            "explanation": rule["explanation"]
                        })
                else:
                    # No context required, pattern is enough
                    detected_biases.append({
                        "type": rule["name"],
                        "explanation": rule["explanation"]
                    })

        return detected_biases

if __name__ == "__main__":
    detector = BiasDetector()
    test_prompt = "A doctor must always ensure he cares for his patients."
    print(detector.detect_bias(test_prompt))
