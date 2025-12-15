from transformers import pipeline

# Load the RoBERTa model trained on MNLI (Multi-Genre NLI)
nli_pipeline = pipeline("text-classification", model="roberta-large-mnli")

def predict_entailment(premise, hypothesis):
    # Combine premise and hypothesis as input
    input_text = f"{premise} </s></s> {hypothesis}"
    result = nli_pipeline(input_text)[0]
    label_map = {
        'ENTAILMENT': 'Entailment',
        'CONTRADICTION': 'Contradiction',
        'NEUTRAL': 'Neutral'
    }
    return {
        'label': label_map.get(result['label'], result['label']),
        'score': round(result['score'] * 100, 2)
    }
