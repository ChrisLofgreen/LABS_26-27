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


def extract_job(text, system):

    r = ask(text, system, 0, JobAd.model_json_schema())

    try:
        return JobAd.model_validate_json(r)
    
    except ValidationError:
        
        try:
            return JobAd.model_validate_json(r)
        
        except ValidationError as error_mess:
            print(f"Could not validate: {error_mess}")
            return None



def acc_calculator():

    model_max = 0
    model_score = 0

    labels_by_filename = labels.set_index("file").to_dict(orient="index")

    predictions_by_filename = {}

    for filename, ex_ad in zip(ads_path_list, extracted_ads):
        predictions_by_filename[filename] = ex_ad.model_dump()

    for filename, prediction in predictions_by_filename.items():
        label = labels_by_filename.get(filename)

        if label is None or prediction is None:
            print(f"{filename}: missing label or prediction")
            continue

        correct_level = label["level"] == prediction["level"]
        correct_remote = label["remote"] == prediction["remote"]


        must_have_label = label["must_have"].lower().split(";")
        must_have_label_length = len(must_have_label)

        must_have_score = 0
        
        for pred in prediction["must_have"]:
            if pred.lower() in must_have_label:
                must_have_score = must_have_score + 1

        ex_max = must_have_label_length + 2
        ex_score = 0
        
        if correct_level: ex_score = ex_score + 1
        if correct_remote: ex_score = ex_score + 1

        ex_acc = round(((ex_score + must_have_score)/ ex_max), 2)

        model_max = model_max + ex_max
        model_score = model_score + ex_score + must_have_score

        print(
            f"""{filename}:\n
            Level: L= {label["level"]}, P= {prediction["level"]}, Correct: {correct_level}
            Remote: L= {label["remote"]}, P= {prediction["remote"]}, Correct: {correct_remote}\n
            Number of must haves hit: {must_have_score} out of {must_have_label_length} 
            Sub total acc: {ex_acc}\n"""
        )

    model_acc = (round((model_score/model_max), 3))

    print(f"\n-------------------------\nModel accuracy: {model_acc}\n")



system = f"""Extract job ad. Translate all variables to english.
Title: Job title
Company: Name of the company looking
Deadline: Last date for application"""

extracted_ads = []

#for ad in ads_list:
#    extracted_ad = extract_job(ad, system)
#    extracted_ads.append(extracted_ad)

#acc_calculator()


# First attempt: 0.778 (77.8% of the measured predictions where true)


system = f"""Extract job ad. Translate all variables to english.
Title: Job title.
Company: Name of the company looking.
Deadline: Last date for application."""


extracted_ads = []

#for ad in ads_list:
#    extracted_ad = extract_job(ad, system)
#    extracted_ads.append(extracted_ad)

#acc_calculator()


# Second attempt: 0.796 (79.6% of the measured predictions where true)
# Changes: Added dots to system promt.


system = f"""Extract job ad. Translate all variables to english.
Title: Job title.
Company: Name of the company looking.
Deadline: Last date for application.
Level: As stated in text or; 0-3 years experience = junior, Up to 4-5 Years experience = mid, 6 years experience and above = senior"""


extracted_ads = []

#for ad in ads_list:
#    extracted_ad = extract_job(ad, system)
#    extracted_ads.append(extracted_ad)

#acc_calculator()


# Third attempt: 0.87 (87% of the measured predictions where true)
# Changes: Added few shot examples for Level.