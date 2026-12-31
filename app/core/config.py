import re
import torch


# Paths

import os
from pathlib import Path

APP_DIR = Path(__file__).resolve().parents[1]  # .../app

XGB_MODEL_PATH = os.getenv(
    "XGB_MODEL_PATH",
    str(APP_DIR / "ml_pipeline" / "email_xgb_model.json"),
)

BERT_MODEL_PATH = "Gaykar/PhishingDistilBERT"

URL_FEATURES = [
    'URL_COUNT', 'USE_OF_IP', 'url_length_max', 'url_length_avg',
    'url_subdom_max', 'url_subdom_avg', 'short_url_count',
    'sus_url_count', 'sus_url_flag', 'dot_count_max', 'dot_count_avg',
    'perc_max', 'perc_avg', 'ques_max', 'ques_avg',
    'hyphen_max', 'hyphen_avg', 'equal_max', 'equal_avg'
]


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
