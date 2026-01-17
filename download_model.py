import os
import sys
from transformers import AutoTokenizer, AutoModel

MODEL_ID = "google/embeddinggemma-300m"
SAVE_DIR = "./model"
TOKEN = os.getenv("HF_TOKEN")

if not TOKEN:
    sys.exit(1)

tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, token=TOKEN)
tokenizer.save_pretrained(SAVE_DIR)
model = AutoModel.from_pretrained(MODEL_ID, token=TOKEN)
model.save_pretrained(SAVE_DIR)