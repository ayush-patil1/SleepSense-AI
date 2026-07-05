import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import os

model_path = os.path.join("app", "Models", "mental_bert_model")
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)
model.eval()

# Classes: ['Anxiety', 'Depression', 'Normal', 'Suicidal']
labels = ['Anxiety', 'Depression', 'Normal', 'Suicidal']

test_phrases = [
    "I'm not happy",
    "I feel sad",
    "I am depressed",
    "I'm fine",
    "I'm not feeling well mentally",
    "Nothing is going right",
    "I can't sleep, I feel empty",
    "I feel great today",
]

for phrase in test_phrases:
    inputs = tokenizer(phrase, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1).numpy()[0]
    t_risk = float(1.0 - probs[2])  # 1 - P(Normal)
    print(f"\n'{phrase}'")
    for label, p in zip(labels, probs):
        print(f"  {label}: {p:.4f}")
    print(f"  → t_risk: {t_risk:.4f}")
