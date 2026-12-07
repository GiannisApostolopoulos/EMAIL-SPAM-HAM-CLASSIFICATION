import os
import numpy as np
from src.ingestion.parse_text_funcs import *
from src.config import DATA_DIR

features = 21 # Update this counter with the current number of features

def vectorize_email(root_dir, email):
    """"""

    words_list = email.split()
    origin = str(os.path.basename(root_dir).lower())
    vector = [0] * (features + 1)

    # Length-related coordinates
    vector[0] = get_number_of_chars(email)
    non_empty_lines = get_number_of_nonempty_lines(email)
    vector[1] = non_empty_lines
    total_lines = get_number_of_total_lines(email)
    vector[2] = total_lines

    # Time-related coordinates
    time_sent = get_local_time_sent(email)
    vector[3] = determine_day_bucket(time_sent)
    week_day = get_weekday_sent(email)
    days_match = {'Mon': 0, 'Tue': 1, 'Wed': 2, 'Thu': 3, 'Fri': 4, 'Sat': 5, 'Sun': 6}
    day_num = days_match.get(week_day.capitalize(), -1) if week_day else -1
    vector[4] = days_match[week_day]

    # Subject-related coordinates
    reply = is_reply(email)
    vector[5] = int(reply)
    vector[6] = subject_non_ascii_ratio(email)
    vector[7] = subject_capitalization_ratio(email)
    vector[8] = subject_punctuation_density(email)

    # Content-related coordinates
    vector[9] = number_of_links(email)
    empty_total_ratio = (total_lines - non_empty_lines) / total_lines if total_lines else 0.0
    vector[10] = empty_total_ratio
    vector[11] = capitalization_frequency(email)
    vector[12] = perc_lines_beginning_greater_than(email)
    vector[13] = avg_word_length(words_list)
    vector[14] = unique_word_ratio(words_list)
    vector[15] = punctuation_count(email)

    # Structure-related coordinates
    vector[16] = int(has_html(email))
    vector[17] = html_tags_count(email)
    vector[18] = img_tags_count(email)
    vector[19] = visible_to_markup_ratio(email)

    # Header-related coordinates
    vector[20] = int(return_path_and_from_align(email))

    # Boolean label with original label: 0: Ham, 1: Spam
    vector[21] = 1 if origin == "all_spam" else 0

    return vector


def X_compute():

    spam_dir = DATA_DIR / "all_spam"
    ham_dir = DATA_DIR / "all_ham"

    # number of valid entries
    n_spam = sum(1 for entry in os.scandir(spam_dir) if entry.is_file())
    n_ham = sum(1 for entry in os.scandir(ham_dir) if entry.is_file())
    total_files = n_spam + n_ham
    
    X = np.zeros((total_files, features + 1))  # +1 for the labels vector

    row_idx = 0
    for folder in [spam_dir, ham_dir]:
        with os.scandir(folder) as entries:
            for entry in entries:
                if not entry.is_file():
                    continue
                with open(entry.path, "r", encoding="utf-8") as f:
                    email_text = f.read()
                X[row_idx, :] = vectorize_email(folder, email_text)
                row_idx += 1

    np.save(DATA_DIR / "X.npy", X)
    return X

if __name__ == "__main__":
    X = X_compute()
    print(f"matrix has been successfully computed with shape: {X.shape()}")
    print(f"Head of the array:/n"{X[:6]})


