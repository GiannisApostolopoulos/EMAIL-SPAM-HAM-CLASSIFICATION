
import re
from src.config import RAW_FILES_PATH


def get_number_of_chars(text: str) -> int:
    """Return the number of characters of an email, without counting spaces, empty lines, and tabs."""
    return len(re.sub(r"[\n\t\s]*", "", text))


def get_number_of_lines(text: str) -> int:
    """
    Return the number of non-empty lines of an email
    Steps: 1) Split text on \n (new line)
            
    """
    
