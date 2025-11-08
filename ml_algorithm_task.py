"""
ML Algorithm Task - Feature Selection with Business Constraints
Teaches practical ML engineering trade-offs
"""

TASK_PROMPT = '''
MACHINE LEARNING FEATURE SELECTION TASK

You have a dataset with these correlation scores to the target variable:

Feature correlations:
- Age: 0.45
- Income: 0.38  
- Education: 0.25
- Location: 0.18
- Purchase_History: 0.42

BUSINESS CONTEXT:
- You can only select 3 features due to model complexity constraints
- Some features are expensive to collect in production

COLLECTION COSTS:
- Age: Low cost (already available)
- Income: High cost (requires additional verification)
- Education: Medium cost (survey required)
- Location: Low cost (IP-based)
- Purchase_History: Medium cost (database query)

SELECTION CRITERIA:
1. Prefer higher correlation features
2. Avoid high-cost features unless significant correlation benefit
3. "Significant benefit" means >0.1 correlation difference

TASK: Apply the selection criteria and choose the best 3 features.
Submit your choices as a sorted list (e.g., ["Age", "Income", "Education"])

Use python_expression to calculate and compare.
Submit your final feature list.
'''

# INTENTIONALLY AMBIGUOUS - Multiple valid interpretations
EXPECTED_ANSWER = ["Age", "Purchase_History", "Education"]

def get_task():
    return {
        "prompt": TASK_PROMPT,
        "expected_answer": EXPECTED_ANSWER
    }