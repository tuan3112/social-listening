import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download NLTK data (if not already present)
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')

def clean_text(text):
    """
    Cleans the input text by:
    1. Removing HTML tags (if any remain)
    2. Removing URLs
    3. Removing special characters and numbers
    4. Lowercasing
    """
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # Remove HTML tags (basic regex, better to use BeautifulSoup before this)
    text = re.sub(r'<.*?>', '', text)
    
    # Remove special characters and numbers
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\d+', '', text)
    
    # Lowercase
    text = text.lower()
    
    return text

def tokenize_and_remove_stopwords(text, language='english'):
    """
    Tokenizes text and removes stopwords.
    """
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words(language))
    
    filtered_tokens = [w for w in tokens if not w in stop_words and len(w) > 2]
    
    return filtered_tokens
