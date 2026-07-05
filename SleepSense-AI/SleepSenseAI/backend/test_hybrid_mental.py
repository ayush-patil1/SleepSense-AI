import sys
sys.path.insert(0, '.')
import os, torch
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

from transformers import AutoTokenizer, AutoModelForSequenceClassification
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

model_path = os.path.join("app", "Models", "mental_bert_model")
tokenizer = AutoTokenizer.from_pretrained(model_path)
text_model = AutoModelForSequenceClassification.from_pretrained(model_path)
text_model.eval()
_vader = SentimentIntensityAnalyzer()

def mental_score(text_msg):
    bert_risk = 0.0
    vader_risk = 0.0

    t_inputs = tokenizer(text_msg, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        t_outputs = text_model(**t_inputs)
        t_probs = torch.nn.functional.softmax(t_outputs.logits, dim=-1).numpy()[0]
    bert_risk = float(1.0 - t_probs[2])

    vader_scores = _vader.polarity_scores(text_msg)
    compound = vader_scores['compound']
    vader_risk = min(1.0, abs(compound)) if compound < 0 else 0.0

    if bert_risk > 0.5:
        t_risk = 0.75 * bert_risk + 0.25 * vader_risk
    else:
        t_risk = 0.50 * bert_risk + 0.50 * vader_risk

    crisis_keywords = ['suicide', 'kill myself', 'end my life', 'want to die', 'hopeless']
    if any(kw in text_msg.lower() for kw in crisis_keywords):
        t_risk = max(t_risk, 0.90)

    return t_risk, bert_risk, vader_risk, compound

tests = [
    "I'm not happy",
    "I feel sad",
    "I am depressed",
    "I'm fine today",
    "Nothing is going right for me",
    "I can't sleep, I feel empty inside",
    "I feel great today",
    "I want to die",
    "I am very anxious about everything",
]

print(f"{'Text':<45} {'t_risk':>7} {'bert':>7} {'vader':>7} {'compound':>9}")
print("-" * 80)
for t in tests:
    risk, bert, vader, comp = mental_score(t)
    print(f"{t:<45} {risk:>7.4f} {bert:>7.4f} {vader:>7.4f} {comp:>+9.4f}")
