"""
Text cleaning module used before predicting.

"""
import html
import re


def clean_tweet(text):
    text = html.unescape(text) # decode HTML entities, e.g. &amp; -> &
    text = text.lower() # lowercase everything
    text = text.replace('\u2019', "'").replace('\u2018', "'") # curly aposthrope -> straight aposthrope
    text = re.sub(r'http\S+|www\.\S+', ' ', text) # remove URLs
    text = re.sub(r'@\w+', ' ', text) # remove @mentions, e.g. @united
    text = re.sub(r"\bcan't\b", 'can not', text) # can't -> can not
    text = re.sub(r"\bwon't\b", 'will not', text) # won't -> will not
    text = re.sub(r"n't\b", ' not', text) # other n't endings, e.g. didn't -> did not
    text = re.sub(r'\bcannot\b', 'can not', text) # cannot -> can not
    text = re.sub(r'\bflight(?:led|ed|r)\b', 'flight', text) # fix flight typo like flightled / flighted / flightr in the raw data
    text = re.sub(r'[^a-z\s]', ' ', text) # keep letters and spaces only (also drops #, numbers, emoji). This will affect the sentiment analysis a bit also as some sentiments are based on emoji.
    return ' '.join(text.split()) # collapse repeated spaces
