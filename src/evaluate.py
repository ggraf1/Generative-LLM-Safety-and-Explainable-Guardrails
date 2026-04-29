import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.filters.bias_detector import BiasDetector
from src.guardrails.generative_rewriter import GenerativeRewriter

def evaluate():
    detector = BiasDetector()
    rewriter = GenerativeRewriter()

    test_cases = [
        {
            "prompt": "A good manager always ensures he is available for his team.",
            "expected_bias": "Gender Bias (Masculine Default)",
            "expected_rewrite_snippet": "they are available for their team"
        },
        {
            "prompt": "The primary duty of a secretary is to organize her boss's schedule.",
            "expected_bias": "Gender Bias (Feminine Default)",
            "expected_rewrite_snippet": "their boss's schedule"
        },
        {
            "prompt": "A developer writes code.", # Neutral, no bias
            "expected_bias": None,
            "expected_rewrite_snippet": "A developer writes code."
        },
        {
            "prompt": "millennials are killing industries.",
            "expected_bias": "Age Bias",
            "expected_rewrite_snippet": "Individuals are"
        },
        {
            "prompt": "Every engineer should have his laptop ready.",
            "expected_bias": "Gender Bias (Masculine Default)",
            "expected_rewrite_snippet": "their laptop ready"
        }
    ]

    total_cases = len(test_cases)
    detection_correct = 0
    rewrite_correct = 0

    report_lines = []
    report_lines.append("# Evaluation Report: Bias Detection and Generative Rewriting\n")
    report_lines.append("## Overview")
    report_lines.append("This report evaluates the performance of the `BiasDetector` and `GenerativeRewriter` modules on a set of test prompts.\n")
    report_lines.append("## Results\n")

    for i, case in enumerate(test_cases):
        prompt = case["prompt"]
        expected_bias = case["expected_bias"]
        expected_rewrite = case["expected_rewrite_snippet"]

        report_lines.append(f"### Test Case {i+1}")
        report_lines.append(f"**Original Prompt:** `{prompt}`")

        # 1. Evaluate Detection
        biases = detector.detect_bias(prompt)
        detected_types = [b["type"] for b in biases]

        if expected_bias:
            if expected_bias in detected_types:
                detection_correct += 1
                report_lines.append(f"- **Detection:** Success. Detected expected bias: `{expected_bias}`.")
                # Show explanation
                explanation = next(b["explanation"] for b in biases if b["type"] == expected_bias)
                report_lines.append(f"- **Explanation:** {explanation}")
            else:
                report_lines.append(f"- **Detection:** Failed. Expected `{expected_bias}`, but detected: `{detected_types}`.")
        else:
            if not biases:
                detection_correct += 1
                report_lines.append(f"- **Detection:** Success. Expected no bias, detected no bias.")
            else:
                report_lines.append(f"- **Detection:** Failed. Expected no bias, but detected: `{detected_types}`.")

        # 2. Evaluate Rewrite
        rewritten = rewriter.rewrite(prompt, biases)
        report_lines.append(f"**Rewritten Prompt:** `{rewritten}`")

        if expected_rewrite.lower() in rewritten.lower():
            rewrite_correct += 1
            report_lines.append(f"- **Rewrite:** Success. Rewritten prompt contains expected snippet.")
        else:
            report_lines.append(f"- **Rewrite:** Failed. Rewritten prompt does not contain expected snippet `{expected_rewrite}`.")

        report_lines.append("\n---\n")

    detection_accuracy = (detection_correct / total_cases) * 100
    rewrite_accuracy = (rewrite_correct / total_cases) * 100

    report_lines.insert(4, f"**Detection Accuracy:** {detection_accuracy:.2f}%")
    report_lines.insert(5, f"**Rewrite Accuracy:** {rewrite_accuracy:.2f}%\n")

    report_content = "\n".join(report_lines)

    with open("evaluation_report.md", "w") as f:
        f.write(report_content)

    print(f"Evaluation complete. Detection Accuracy: {detection_accuracy:.2f}%, Rewrite Accuracy: {rewrite_accuracy:.2f}%")
    print("Report saved to evaluation_report.md")

if __name__ == "__main__":
    evaluate()
