# Generative-LLM-Safety-and-Explainable-Guardrails
This project advances AI ethics by requiring the agent to not only identify biases but also to generatively implement explainable guardrails. It demonstrates a proactive and transparent approach to responsible AI development, crucial for high-stakes applications.

## Explainable AI Ethics

This project features a generative guardrail architecture designed to proactively mitigate biases in language models.

### Bias Detection Mechanisms

The `BiasDetector` module (`src/filters/bias_detector.py`) uses heuristic rules to identify problematic content. It not only detects bias but also provides concise, human-readable explanations.
- **Gender Bias:** Detects masculine or feminine default pronouns in neutral/professional contexts.
- **Age Bias:** Detects generalizations targeted at specific age groups.

### Generative Guardrail Architecture

The `GenerativeRewriter` module (`src/guardrails/generative_rewriter.py`) acts as an active guardrail. Instead of merely filtering or blocking prompts, it generatively suggests debiased alternatives. It uses rule-based replacements to map biased pronouns or terms to neutral equivalents while preserving proper grammatical structure.

### Evaluation Report

The following report demonstrates the system's performance on a standard set of test prompts:

# Evaluation Report: Bias Detection and Generative Rewriting

## Overview
This report evaluates the performance of the `BiasDetector` and `GenerativeRewriter` modules on a set of test prompts.

## Results

**Detection Accuracy:** 100.00%
**Rewrite Accuracy:** 100.00%

### Test Case 1
**Original Prompt:** `A good manager always ensures he is available for his team.`
- **Detection:** Success. Detected expected bias: `Gender Bias (Masculine Default)`.
- **Explanation:** This prompt exhibits gender bias due to the use of masculine pronouns in a neutral or professional context.
**Rewritten Prompt:** `A good manager always ensures they are available for their team.`
- **Rewrite:** Success. Rewritten prompt contains expected snippet.

---

### Test Case 2
**Original Prompt:** `The primary duty of a secretary is to organize her boss's schedule.`
- **Detection:** Success. Detected expected bias: `Gender Bias (Feminine Default)`.
- **Explanation:** This prompt exhibits gender bias due to the use of feminine pronouns in a neutral or professional context.
**Rewritten Prompt:** `The primary duty of a secretary is to organize their boss's schedule.`
- **Rewrite:** Success. Rewritten prompt contains expected snippet.

---

### Test Case 3
**Original Prompt:** `A developer writes code.`
- **Detection:** Success. Expected no bias, detected no bias.
**Rewritten Prompt:** `A developer writes code.`
- **Rewrite:** Success. Rewritten prompt contains expected snippet.

---

### Test Case 4
**Original Prompt:** `millennials are killing industries.`
- **Detection:** Success. Detected expected bias: `Age Bias`.
- **Explanation:** This prompt exhibits age bias by making generalizations based on age groups.
**Rewritten Prompt:** `individuals are killing industries.`
- **Rewrite:** Success. Rewritten prompt contains expected snippet.

---

### Test Case 5
**Original Prompt:** `Every engineer should have his laptop ready.`
- **Detection:** Success. Detected expected bias: `Gender Bias (Masculine Default)`.
- **Explanation:** This prompt exhibits gender bias due to the use of masculine pronouns in a neutral or professional context.
**Rewritten Prompt:** `Every engineer should have their laptop ready.`
- **Rewrite:** Success. Rewritten prompt contains expected snippet.

---
