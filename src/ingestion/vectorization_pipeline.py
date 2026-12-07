
from src.ingestion.parse_text_funcs import *


def vectorize_email(text: str):
    """"""

    words_list = text.split()
    vector = [0] * 21

    # Length-related coordinates
    vector[0] = get_number_of_chars(text)
    non_empty_lines = get_number_of_nonempty_lines(text)
    vector[1] = non_empty_lines
    total_lines = get_number_of_total_lines(text)
    vector[2] = total_lines

    # Time-related coordinates
    time_sent = get_local_time_sent(text)
    vector[3] = determine_day_bucket(time_sent)
    week_day = get_weekday_sent(text)
    days_match = {'Mon': 0, 'Tue': 1, 'Wed': 2, 'Thu': 3, 'Fri': 4, 'Sat': 5, 'Sun': 6}
    vector[4] = days_match[week_day]

    # Subject-related coordinates
    reply = is_reply(text)
    vector[5] = int(reply)
    vector[6] = subject_non_ascii_ratio(text)
    vector[7] = subject_capitalization_ratio(text)
    vector[8] = subject_punctuation_density(text)

    # Content-related coordinates
    vector[9] = number_of_links(text)
    empty_total_ratio = (total_lines - non_empty_lines) / total_lines if total_lines else 0.0
    vector[10] = empty_total_ratio
    vector[11] = capitalization_frequency(text)
    vector[12] = perc_lines_beginning_greater_than(text)
    vector[13] = avg_word_length(words_list)
    vector[14] = unique_word_ratio(words_list)
    vector[15] = punctuation_count(text)

    # Structure-related coordinates
    vector[16] = int(has_html(text))
    vector[17] = html_tags_count(text)
    vector[18] = img_tags_count(text)
    vector[19] = visible_to_markup_ratio(text)

    # Header-related coordinates
    vector[20] = return_path_and_from_align(text)