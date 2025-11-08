# RL Environment Engineer Assessment Submission

## Task Overview
ML feature selection task that teaches balancing model performance with business constraints.

## Results
- **Success Rate**: 30% (3/10 successful runs)
- **Model**: Claude-3-5-Haiku
- **Testing**: 10 sequential iterations

## Technical Details
- **Task Type**: Feature selection with cost constraints
- **Educational Value**: Teaches production ML trade-off analysis
- **Difficulty Calibration**: 30% success rate within 10-40% target range
- **Failure Diversity**: Multiple interpretation paths observed

## Files Description
- `ml_algorithm_task.py` - Main task implementation with feature selection logic
- `main.py` - Evaluation framework with task integration

## Business Logic
The task requires selecting optimal features considering:
- Correlation scores (0.18-0.45 range)
- Collection costs (Low/Medium/High)
- Business rules for cost-benefit trade-offs

Correct solution prioritizes cost-effective high-correlation features.