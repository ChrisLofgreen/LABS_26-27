from pathlib import Path
import ollama, json
from pydantic import BaseModel, ValidationError
from typing import Literal
import pandas as pd

MODEL = "llama3.2"
DATA = Path(__file__).parent
ADS = DATA/"job_ads"

labels = pd.read_csv(DATA/"job_labels.csv")

ads_list = []
ads_path_list = []

for file_path in ADS.glob("*.txt"):
    text = file_path.read_text()
    ads_list.append(text)
    ads_path_list.append(file_path.name)



def ask(prompt, system=None, temperature=0.7, form=None):
    """Send one prompt to the model and return the answer as text."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    response = ollama.chat(model=MODEL, messages=messages, options={"temperature": temperature}, format=form)
    return response.message.content


class JobAd(BaseModel):
    title: str
    company: str
    level: Literal["junior", "mid", "senior", "unknown"]
    remote: Literal["remote", "hybrid", "on-site", "unknown"]
    must_have: list
    nice_to_have: list
    salary: str | None
    deadline: str | None


def extract_job(text):
    system = f"""Extract job ad. Translate all variables to english.
    Title: Job title
    Company: Name of the company looking
    Deadline: Last date for application"""

    r = ask(text, system, 0, JobAd.model_json_schema())

    try:
        return JobAd.model_validate_json(r)
    
    except ValidationError:
        
        try:
            return JobAd.model_validate_json(r)
        
        except ValidationError as error_mess:
            print(f"Could not validate: {error_mess}")
            return None


extracted_ads = []

for ad in ads_list:
    extracted_ad = extract_job(ad)
    extracted_ads.append(extracted_ad)

labels_by_filename = labels.set_index("file").to_dict(orient="index")

predictions_by_filename = {}

for filename, ex_ad in zip(ads_path_list, extracted_ads):
    predictions_by_filename[filename] = ex_ad.model_dump()

for filename, prediction in predictions_by_filename.items():
    label = labels_by_filename.get(filename)

    if label is None or prediction is None:
        print(f"{filename}: missing label or prediction")
        continue

    print(
        f"{filename}\n: "
        f"level label: {label["level"]}, level pred: {prediction["level"]} "
        f"remote label: {label["remote"]}, remote pred: {prediction["remote"]}"
    )

