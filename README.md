# HeartWise AI

HeartWise AI is an educational Streamlit application for binary heart disease classification.

## Run locally

```bash
cd HeartWise
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit.

## Deploy on Streamlit Community Cloud

1. Push this `HeartWise` folder or its repository to GitHub.
2. Open Streamlit Community Cloud and create a new app.
3. Select the repository and set the main file to `HeartWise/app.py` if the repository root contains the folder.
4. Set the Python dependency file to `HeartWise/requirements.txt` if requested.
5. Deploy.

If `HeartWise` is uploaded as the repository root, use:

- Main file: `app.py`
- Requirements file: `requirements.txt`

## Model and privacy

- The existing model is loaded from `model.joblib`.
- The model supports exactly these 11 features:
  `Age`, `Sex`, `ChestPainType`, `RestingBP`, `Cholesterol`, `FastingBS`,
  `RestingECG`, `MaxHR`, `ExerciseAngina`, `Oldpeak`, `ST_Slope`.
- The application does not retrain or replace the model.
- The app does not claim to provide a medical diagnosis.

## Project structure

```text
HeartWise/
  app.py
  model.joblib
  requirements.txt
  assets/
  pages/
  utils/
```
