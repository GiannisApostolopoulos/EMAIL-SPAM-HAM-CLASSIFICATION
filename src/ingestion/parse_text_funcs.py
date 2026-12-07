
import re
import string
from html import unescape
from email.utils import parseaddr


# ================== Length of email related funcs ==================
def get_number_of_chars(text: str) -> int:
    """Return the number of characters of an email, without counting spaces, empty lines, and tabs."""
    return len(re.sub(r"[\n\t\s]*", "", text))


def get_number_of_nonempty_lines(text: str) -> int:
    """
    Return the number of non-empty lines of an email
    Steps:  1) Split text on \n (new line) 
            2) Convert the list to set, to get rid of duplicates (they will be the empty lines, represented as empty strings)
            3) Get the length of the list and subtract one (for the "unique" empty string that remains in the set)
    """
    return len(set(text.split('\n'))) - 1


def get_number_of_total_lines(text: str) -> int:
    return len(text.split('\n'))


# ================== Time-related funcs ==================
def get_local_time_sent(text: str) -> int:
    """Get the (local) hour of the day the email was sent"""
    match = re.search(
        r'^Date:\s+\w{3},\s+\d{1,2}\s+\w{3}\s+\d{4}\s+(\d{2}):\d{2}:\d{2}',
        text,
        re.MULTILINE | re.IGNORECASE
    )
    return int(match.group(1)) if match else None


def determine_day_bucket(time: int) -> int:
    match time:
        case None:
            return None
        case n if 4 <= n < 7:       # Very early
            return 1
        case n if 7 <= n < 11:      # Early
            return 2
        case n if 11 <= n < 17:     # Midday
            return 3
        case n if 17 <= n < 23:     # Late
            return 4
        case n if n == 23 or n < 4: # Very late
            return 5
        case _:
            return None


def get_weekday_sent(text: str) -> str:
    """Get the weekday the email was sent"""

    date_matches = re.findall(
        r'^Date:\s+(\w{3}),\s+\d{1,2}\s+\w{3}\s+\d{4}',
        text,
        re.MULTILINE | re.IGNORECASE
    )
    return date_matches[0] if len(date_matches) == 1 else None


# ================== Subject-related funcs ==================
def is_reply(text: str) -> bool:
    return "Subject: Re: " in text


def subject_non_ascii_ratio(text: str) -> float:
    """Return the ratio of non ASCII to total characters in the subject of the email"""

    # Find all lines beginning with "Subject: "
    subject_matches = re.findall(r'^Subject:\s*(.*)$', text, re.MULTILINE | re.IGNORECASE)
    # If there is more than 1, return None (for now)
    if len(subject_matches) != 1:
        return None
    title = subject_matches[0]
    clean = title.replace(' ', '')
    total = len(clean)
    num_ascii = len([c for c in clean if ord(c) <= 127])
    return (total - num_ascii) / total if total else 0.0


def subject_capitalization_ratio(text: str) -> float:
    """Return the ratio of capital to total characters in the subject of the email"""

    # Find all lines beginning with "Subject: "
    subject_matches = re.findall(r'^Subject:\s*(.*)$', text, re.MULTILINE | re.IGNORECASE)
    # If there is more than 1, return None (for now)
    if len(subject_matches) != 1:
        return None
    
    title = subject_matches[0]
    total = len(title.replace(' ', ''))
    capitals = len([c for c in title if c.isupper()])
    return capitals / total if total else 0


def subject_punctuation_density(text: str) -> float:
    """Return punctuation density (punctutation to total *words*) of subjest. Remove 'Re: ' first."""
    
    # Find all lines beginning with "Subject: "
    subject_matches = re.findall(r'^Subject:\s*(.*)$', text, re.MULTILINE | re.IGNORECASE)
    # If there is more than 1, return None (for now)
    if len(subject_matches) != 1:
        return None

    title = subject_matches[0]
    title = title.replace('Re: ', '')
    total_words = len(title.split())
    num_puncs = len([c for c in title if c in ".,?!;:"])
    return num_puncs / total_words if total_words else 0


# ================== Content-related funcs ==================
def number_of_links(text: str) -> int:
    """Count the number of links (and hyperlinks) contained in the email"""
    return text.count("http")


def empty_to_total_lines_ratio(text: str) -> float:
    """Will be implemented in the pipeline using the result of the two respective method"""
    pass


def capitalization_frequency(text: str) -> float:
    """Number of words that are full capital, to total number of words"""
    words = text.split()
    n_capitals = len([word for word in words if word.isupper()])
    return n_capitals / len(words) if words else None


def perc_lines_beginning_greater_than(text: str) -> float:
    """Get the percentage of lines in the email beginning with '>' (omitting empty lines)"""
    total, count = 0, 0
    for line in [s for s in text.splitlines() if s]:
        if line.startswith('>'):
            count += 1
        total += 1
    return count / total if total else None


def avg_word_length(words: list[str]) -> float:
    """Param: 'words' will be the text.split() result"""
    num = sum(len(word) for word in words)
    denom = len(words)
    return num / denom if denom else None


def unique_word_ratio(words: list[str]) -> float:
    """Unique words vs total words ratio. Param: 'words' will be the text.split() result"""
    total = len(words)
    unique = len(set(words))
    return unique / total if total else None


def punctuation_count(text: str) -> int:
    """Count the literal number of punctuation characters in the email"""
    return len(''.join(char for char in text if char in string.punctuation))


# ================== Body structure & HTML ==================
def has_html(text: str) -> bool: 
    return '<html' in text.lower()


def html_tags_count(text: str) -> int:
    """Count how many closing HTML tags are present"""
    return text.count('</')


def img_tags_count(text: str) -> int:
    return text.count('<img>')


def visible_to_markup_ratio(text: str) -> float:
    """Calculate the ratio of visible text characters to HTML markup characters."""
    markup = re.findall(r'<[^>]+>', text)
    markup_length = sum(len(tag) for tag in markup)

    visible_text = re.sub(r'<[^>]+>', '', text)
    visible_text = unescape(visible_text)

    if markup_length == 0:
        return 0.0

    return len(visible_text) / markup_length


# ================== Header-related funcs ==================
def return_path_and_from_align(text: str) -> bool:
    """Check whether the Return-Path and From email addresses match."""
    return_path = re.search(r"(?im)^Return-Path:\s*(.*?)\s*$", text)
    from_header = re.search(r"(?im)^From:\s*(.*?)\s*$", text)

    if not return_path or not from_header:
        return False

    return_addr = parseaddr(return_path.group(1))[1]
    from_addr = parseaddr(from_header.group(1))[1]

    return bool(return_addr and from_addr and
                return_addr.casefold() == from_addr.casefold())


