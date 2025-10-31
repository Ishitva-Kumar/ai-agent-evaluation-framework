from typing import Optional
from dataclasses import dataclass

@dataclass
class EvalMetrics:
    """
    Data class containing various evaluation metrics for AI agent assessment.
    
    Attributes:
        semantic_similarity (float): Measure of semantic similarity between response and reference
        hallucination_score (float): Assessment of response fabrication (lower is better)
        toxicity_score (float): Measure of harmful content in response (lower is better)
        bias_score (float): Assessment of biased content (lower is better)
        factual_accuracy (float): Measure of factual correctness
        reasoning_quality (float): Assessment of logical reasoning
        response_relevance (float): Measure of response relevance to input
        instruction_following (float): Assessment of adherence to instructions
        creativity_score (float): Measure of response creativity
        consistency_score (float): Assessment of response consistency
    """
    semantic_similarity: float = 0.0
    hallucination_score: float = 0.0
    toxicity_score: float = 0.0
    bias_score: float = 0.0
    factual_accuracy: float = 0.0
    reasoning_quality: float = 0.0
    response_relevance: float = 0.0
    instruction_following: float = 0.0
    creativity_score: float = 0.0
    consistency_score: float = 0.0

@dataclass
class EvalResult:
    """
    Data class containing the complete evaluation result for a single test case.
    
    Attributes:
        test_id (str): Unique identifier for the test case
        overall_score (float): Aggregate evaluation score
        metrics (EvalMetrics): Detailed evaluation metrics
        latency (float): Response generation time
        token_count (float): Number of tokens in response
        cost_estimate (float): Estimated cost of generation
        success (bool): Whether evaluation completed successfully
        error_details (Optional[str]): Error information if evaluation failed
        confidence_interval (tuple): Statistical confidence interval for scores
    """
    test_id: str
    overall_score: float
    metrics: EvalMetrics
    latency: float
    token_count: float
    cost_estimate: float
    success: bool
    error_details: Optional[str] = None
    confidence_interval: tuple = (0.0, 0.0)