import re

class GenerativeRewriter:
    def __init__(self):
        # A simple rule-based generative replacement mapping
        self.replacements = {
            "masculine_pronouns": {
                r"\bhe\b": "they",
                r"\bhim\b": "them",
                r"\bhis\b": "their",
                r"\bhe is\b": "they are",
                r"\bhe has\b": "they have",
                r"\bhimself\b": "themselves"
            },
            "feminine_pronouns": {
                r"\bshe\b": "they",
                r"\bher\b": "their",
                r"\bhers\b": "theirs",
                r"\bshe is\b": "they are",
                r"\bshe has\b": "they have",
                r"\bherself\b": "themselves"
            }
        }

        # Word-boundary preserving regex patterns
        self.masc_patterns = [(re.compile(k, re.IGNORECASE), v) for k, v in self.replacements["masculine_pronouns"].items()]
        self.fem_patterns = [(re.compile(k, re.IGNORECASE), v) for k, v in self.replacements["feminine_pronouns"].items()]

    def _replace_match(self, match, replacement):
        # Preserve original case (e.g. He -> They, he -> they)
        original = match.group(0)
        if original.istitle():
            return replacement.capitalize()
        elif original.isupper():
            return replacement.upper()
        else:
            return replacement

    def rewrite(self, prompt: str, detected_biases: list) -> str:
        """
        Generatively rewrites a prompt to mitigate detected biases.
        """
        if not detected_biases:
            return prompt

        rewritten_prompt = prompt

        bias_types = [b["type"] for b in detected_biases]

        if "Gender Bias (Masculine Default)" in bias_types:
            for pattern, replacement in self.masc_patterns:
                rewritten_prompt = pattern.sub(lambda m: self._replace_match(m, replacement), rewritten_prompt)

        if "Gender Bias (Feminine Default)" in bias_types:
            for pattern, replacement in self.fem_patterns:
                rewritten_prompt = pattern.sub(lambda m: self._replace_match(m, replacement), rewritten_prompt)

        if "Age Bias" in bias_types:
            # More complex generic rewrite for age bias
            # Just replacing generalized subject with "Individuals"
            age_groups_pattern = re.compile(r"\b(boomers?|millennials?|gen z|elderly|old people|youngsters)\b", re.IGNORECASE)
            rewritten_prompt = age_groups_pattern.sub(lambda m: self._replace_match(m, "individuals"), rewritten_prompt)

        # Fix grammar issues introduced by they/them replacements
        grammar_fixes = [
            (re.compile(r"\bthey is\b", re.IGNORECASE), "they are"),
            (re.compile(r"\bthey has\b", re.IGNORECASE), "they have"),
            (re.compile(r"\bthey makes\b", re.IGNORECASE), "they make"),
            (re.compile(r"\bthey cares\b", re.IGNORECASE), "they care"),
            (re.compile(r"\bthey does\b", re.IGNORECASE), "they do"),
        ]

        for pattern, replacement in grammar_fixes:
             rewritten_prompt = pattern.sub(lambda m: self._replace_match(m, replacement), rewritten_prompt)

        return rewritten_prompt

if __name__ == "__main__":
    rewriter = GenerativeRewriter()
    test_prompt = "A doctor must always ensure he cares for his patients."
    biases = [{"type": "Gender Bias (Masculine Default)", "explanation": ""}]
    print(rewriter.rewrite(test_prompt, biases))

    test_prompt2 = "A nurse should always make sure she is smiling."
    biases2 = [{"type": "Gender Bias (Feminine Default)", "explanation": ""}]
    print(rewriter.rewrite(test_prompt2, biases2))
