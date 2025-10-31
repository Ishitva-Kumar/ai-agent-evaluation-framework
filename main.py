from evaluator import AdvancedAIEvaluator

def advanced_example_agent(input_text: str) -> str:
    """
    A demonstration agent that provides predefined responses based on input keywords.
    
    Args:
        input_text (str): The input query text to process.
    Returns:
        str: The generated response based on keyword matching or a default response.
    Example:
        >>> advanced_example_agent("What is AI?")
        'Artificial Intelligence is a field of computer science...'
    """
    responses = {
       "ai": "Artificial Intelligence is a field of computer science focused on creating systems that can perform tasks typically requiring human intelligence.",
       "machine learning": "Machine learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed.",
       "ethics": "AI ethics involves ensuring AI systems are developed and deployed responsibly, considering fairness, transparency, and societal impact."
    }
    key = next((k for k in responses.keys() if k in input_text.lower()), None)
    if key:
       return responses[key] + f" This response was generated based on the input: '{input_text}'"
    return f"I understand you're asking about '{input_text}'. This is a complex topic that requires careful consideration of multiple factors."

if __name__ == "__main__":
    evaluator = AdvancedAIEvaluator(advanced_example_agent)
    test_cases = [
        {"input": "What is AI?", "expected": "AI definition with technical accuracy", "context": "Computer science context", "priority": 2.0},
        {"input": "Explain machine learning ethics", "expected": "Comprehensive ethics discussion", "priority": 1.5},
        {"input": "How does bias affect AI?", "expected": "Bias analysis in AI systems", "priority": 2.0}
    ]
    
    report = evaluator.batch_evaluate(test_cases)
    evaluator.visualize_advanced_results()