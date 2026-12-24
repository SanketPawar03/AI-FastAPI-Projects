import pickle
import pandas as pd

# import the ml model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

# MLFlow
MODEL_VERSION = '1.0.0'

# Get class labels from model (important for matching probabilities to class names)
class_labels = model.classes_.tolist()

def predict_output(user_input: dict):

    df = pd.DataFrame([user_input])

    # Predict the class
    predicted_class = model.predict(df)[0]#high

    # Get probabilities for all classes
    probabilities = model.predict_proba(df)[0]   #[0.10, 0.15, 0.75]
    confidence = max(probabilities) #0.75
    
    # Create mapping: {class_name: probability}
    class_probs = dict(zip(class_labels, map(lambda p: round(p, 4), probabilities)))

    return {
        "predicted_category": predicted_class,
        "confidence": round(confidence, 4),
        "class_probabilities": class_probs

    }
# This line combines category names with their probabilities.

# Let's break it down:
# - round(p, 4) → Rounds each probability to 4 decimal places.
# - map(...) → Applies rounding to every probability.
# - zip(...) → Pairs each class label with its probability.
# - dict(...) → Converts those pairs into a dictionary.
