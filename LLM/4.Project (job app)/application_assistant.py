from pathlib import Path
import ollama, json
from pydantic import BaseModel, ValidationError
from typing import Literal

MODEL = "llama3.2"
DATA = Path(__file__).parent
ADS = DATA/"job_ads"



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

    

    system = """Extract job ad. If ad is not in english, first translate to english"""
    r = ask(text, system, 0, JobAd.model_json_schema())
    return r



ads_list = []

for file_path in ADS.glob("*.txt"):
    text = file_path.read_text()
    ads_list.append(text)


for ad in ads_list:
    print(extract_job(ad))