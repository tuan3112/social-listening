import yake

def extract_keywords(text, language='en', max_ngram_size=3, deduplication_threshold=0.9, num_keywords=10):
    """
    Extracts keywords from text using YAKE (Unsupervised).
    
    Args:
        text (str): The text to extract keywords from.
        language (str): Language code (e.g., 'en').
        max_ngram_size (int): Max size of n-grams.
        deduplication_threshold (float): Threshold for deduplication.
        num_keywords (int): Number of keywords to return.
        
    Returns:
        list: List of tuples (keyword, score). Note: Lower score is better.
    """
    kw_extractor = yake.KeywordExtractor(
        lan=language, 
        n=max_ngram_size, 
        dedupLim=deduplication_threshold, 
        top=num_keywords, 
        features=None
    )
    
    keywords = kw_extractor.extract_keywords(text)
    
    # Sort by score (lower is better, but for display we might want to invert or just show rank)
    return keywords

def aggregate_keywords(posts_text_list):
    """
    Aggregates keywords from a list of post texts.
    This is a simple aggregation strategy: concatenate all text and extract.
    For very large datasets, we might want to extract per post and then count frequencies.
    """
    full_text = " ".join(posts_text_list)
    return extract_keywords(full_text, num_keywords=20)
