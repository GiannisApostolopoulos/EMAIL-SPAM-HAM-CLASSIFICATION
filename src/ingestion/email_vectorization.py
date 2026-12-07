
import os
import numpy as np
from src.ingestion.parse_text_funcs import *
from src.config import DATA_DIR, NUMERICAL_DATA, SPAM_EMAILS_PATH, HAM_EMAILS_PATH

features = 21 # Update this counter with the current number of features

def vectorize_email(email_text):
    """"""

    words_list = email_text.split()
    vector = np.zeros(features, dtype=np.float64)

    # Length-related coordinates
    vector[0] = get_number_of_chars(email_text)
    non_empty_lines = get_number_of_nonempty_lines(email_text)
    vector[1] = non_empty_lines
    total_lines = get_number_of_total_lines(email_text)
    vector[2] = total_lines

    # Time-related coordinates
    time_sent = get_local_time_sent(email_text)
    vector[3] = determine_day_bucket(time_sent)
    week_day = get_weekday_sent(email_text)
    days_match = {'Mon': 0, 'Tue': 1, 'Wed': 2, 'Thu': 3, 'Fri': 4, 'Sat': 5, 'Sun': 6}
    day_num = days_match.get(week_day.capitalize(), -1) if week_day else -1
    vector[4] = day_num

    # Subject-related coordinates
    reply = is_reply(email_text)
    vector[5] = int(reply)
    vector[6] = subject_non_ascii_ratio(email_text)
    vector[7] = subject_capitalization_ratio(email_text)
    vector[8] = subject_punctuation_density(email_text)

    # Content-related coordinates
    vector[9] = number_of_links(email_text)
    empty_total_ratio = (total_lines - non_empty_lines) / total_lines if total_lines else 0.0
    vector[10] = empty_total_ratio
    vector[11] = capitalization_frequency(email_text)
    vector[12] = perc_lines_beginning_greater_than(email_text)
    vector[13] = avg_word_length(words_list)
    vector[14] = unique_word_ratio(words_list)
    vector[15] = punctuation_count(email_text)

    # Structure-related coordinates
    vector[16] = int(has_html(email_text))
    vector[17] = html_tags_count(email_text)
    vector[18] = img_tags_count(email_text)
    vector[19] = visible_to_markup_ratio(email_text)

    # Header-related coordinates
    vector[20] = int(return_path_and_from_align(email_text))

    return vector


def X_compute():

    os.makedirs(NUMERICAL_DATA, exist_ok=True)

    # number of valid entries
    n_spam = sum(1 for entry in os.scandir(SPAM_EMAILS_PATH) if entry.is_file())
    n_ham = sum(1 for entry in os.scandir(HAM_EMAILS_PATH) if entry.is_file())
    total_emails = n_spam + n_ham

    # Pre-allocate memory to save some time
    X = np.zeros((total_emails, features))
    y = np.empty((total_emails))

    row_idx = 0

    for ele in os.listdir(SPAM_EMAILS_PATH):
        with open(SPAM_EMAILS_PATH / ele, 'r') as f:
            text = f.read()
        X[row_idx] = vectorize_email(text)
        y[row_idx] = 1
        row_idx += 1

    for ele in os.listdir(HAM_EMAILS_PATH):
        with open(HAM_EMAILS_PATH / ele, 'r') as f:
            text = f.read()
        X[row_idx] = vectorize_email(text)
        y[row_idx] = 0
        row_idx += 1

    np.save(NUMERICAL_DATA / "X.npy", X)
    np.save(NUMERICAL_DATA / "y.npy", y)


if __name__ == "__main__":
    X_compute()