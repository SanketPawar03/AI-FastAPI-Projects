# Insurance Premium Prediction — FastAPI Demo

An educational API and Streamlit frontend for serving a classification model with validated inputs and category probabilities. The supplied archive includes FastAPI, Pydantic schemas, a model-serving module, Dockerfile and Streamlit frontend.

## Run locally

1. Install Python 3.11 dependencies: pip install -r requirements.txt.
2. Place your own trusted compatible model artifact at model/model.pkl. The serialized model from the supplied archive is not included in this public source-only copy; never unpickle an untrusted artifact.
3. Start the API: uvicorn app:app --reload.
4. Open API docs at http://127.0.0.1:8000/docs, or run streamlit run frontend.py.

The frontend now defaults to the local API. INSURANCE_API_URL can override it.

This is a source-code demo only. Do not use it to make real insurance eligibility, pricing, or health decisions; the model provenance, accuracy, fairness, licensing and runtime behavior have not been verified. No real personal records are included.
