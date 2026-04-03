from transformers import pipeline, TextClassificationPipeline


def load_classifier() -> TextClassificationPipeline:
    print("Loading text classification model...")
    # model_path = str(Path(__file__).parent.parent.parent / "alephbert_medical_model")
    model_path = "annaadar/MedTextBERT"
    tokenizer_path = "onlplab/alephbert-base"
    classifier_pipeline: TextClassificationPipeline = pipeline("text-classification", model=model_path,
                                                               tokenizer=tokenizer_path)
    return classifier_pipeline
