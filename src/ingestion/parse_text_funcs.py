
import re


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
        case None:
            return None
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


def is_reply(text: str) -> bool:
    return "Subject: Re: " in text


# ================== Subject-related funcs ==================
def subject_non_ascii_ratio(text: str) -> float:
    """Return the ratio of non ASCII to total characters in the subject of the email"""

    # Find all lines beginning with "Subject: "
    subject_matches = re.findall(r'^Subject:\s*(.*)$', text, re.MULTILINE | re.IGNORECASE)
    # If there is more than 1, return None (for now)
    if len(subject_matches) != 1:
        return None
    title = subject_matches[0]
    total = len(title.replace(' ', ''))
    num_ascii = len([c for c in title if 0<=ord(c)<=127])
    return (total - num_ascii) / total if total else 0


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


