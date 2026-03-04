"""Classification prompt template."""

PROMPT = """
Classify into: {categories}
Text: {text}
Category:"""

categories = ["tech", "sports", "politics"]
print(PROMPT.format(categories=categories, text="New GPU release"))
