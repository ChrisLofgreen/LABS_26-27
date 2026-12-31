from pathlib import Path
import ollama, json
from pydantic import BaseModel, ValidationError
from typing import Literal
import pandas as pd
import re

MODEL = "llama3.2"
DATA = Path(__file__).parent
ADS = DATA/"job_ads"
CVS = DATA/"cvs"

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
    salary: str | None = "unknown"
    deadline: str | None = "unknown"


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


#extracted_ads = []

#for ad in ads_list:
#    extracted_ad = extract_job(ad, system)
#    extracted_ads.append(extracted_ad)

#acc_calculator()


# Third attempt: 0.87 (87% of the measured predictions where true)
# Changes: Added few shot examples for Level.

# Why this is better: Level can be both a stated label, but it can also be an exact representation of years of experience.
# Based on this training set these rules (and probably in general) are better than random. If there is time I think this can be improved more.



# Calculate how many times salary or deadline is invented:


def sa_dl_calculator():

    labels_by_filename = labels.set_index("file").to_dict(orient="index")

    texts_by_filename = dict(zip(ads_path_list, ads_list))

    predictions_by_filename = {}

    for filename, ex_ad in zip(ads_path_list, extracted_ads):
        predictions_by_filename[filename] = ex_ad.model_dump()

    for filename, prediction in predictions_by_filename.items():
        label = labels_by_filename.get(filename)

        if label is None or prediction is None:
            print(f"{filename}: missing label or prediction")
            continue
        
        label["text"] = texts_by_filename.get(filename, "").lower()

        must_have_label = label["must_have"].lower().split(";")
        must_have_prediction = [val.lower() for val in prediction["must_have"]]

        made_up_mh = 0

        for pred in must_have_prediction:
            if pred not in label["text"]:
                made_up_mh += 1

        print(
            f"""{filename}:\n
            Salary: L= {label["salary"]}, P= {prediction["salary"]}
            Deadline: L= {label["deadline"]}, P= {prediction["deadline"]}\n
            Must have: L= {must_have_label}, P= {must_have_prediction}
            Made up must haves: {made_up_mh}\n"""
        )

    

system = f"""Extract job ad. Translate all variables to english.
Title: Job title.
Company: Name of the company looking.
Must_have: Exactly as stated in text but only tech skills allowed.
Deadline: Last date for application, not specified = unknown.
Level: As stated in text or; 0-3 years experience = junior, Up to 4-5 Years experience = mid, 6 years experience and above = senior"""

#extracted_ads = []

#for ad in ads_list:
#    extracted_ad = extract_job(ad, system)
#    extracted_ads.append(extracted_ad)

#sa_dl_calculator()


# Comment: the model had all salaries and deadlines right from the beginning, but had different wordings for 'unknown', so I changed in the schema to make
# None = 'unknown' which worked for salary every time. Wasnt 100% for deadline though so I added 'not specified = unknown' in the system promt which fixed it.
# I had 4 'made up' must haves but they where just stated slightly differently than in the text, so add added the criterium 'Exactly as stated in text'
# In the system promt, which fixed it. The "skills" in the tech-ninja example is harder as they are in fact "skills" or at least drukenly stated
# personal attributes. :) They are not made up. I'll let them be for now.



# CVS

with open(CVS/"jordan_lee.txt") as file:
    jordan_lee = file.read()

with open(CVS/"sam_rivera.txt") as file:
    sam_rivera = file.read()


class Employment(BaseModel):
    role: str
    place: str
    years: str

class Profile(BaseModel):
    name: str
    skills: list
    experience: list[Employment]
    education: list


def extract_profile(text):

    system = f"""
    Extract CV. 
    Experience: role, place, years.
    """

    r = ask(text, system, 0, Profile.model_json_schema())

    try:
        return Profile.model_validate_json(r)
    
    except ValidationError:
        
        try:
            return Profile.model_validate_json(r)
        
        except ValidationError as error_mess:
            print(f"Could not validate: {error_mess}")
            return None

        
class Match(BaseModel):
    skill: str
    met: bool
    evidence: str | None


def match(job, cv_text):

    job_system = f"""Extract job ad. Variables in English.
    Title: Job title.
    Company: Name of the company looking.
    Must_have: Exactly as stated in text but only tech skills allowed.
    Deadline: Last date for application, not specified = unknown.
    Level: As stated in text or; 0-3 years experience = junior, Up to 4-5 Years experience = mid, 6 years experience and above = senior"""

    
    job_extract = extract_job(job, job_system)

    must_have = job_extract.must_have

    results = []

    for mh in must_have:

        match_system = f"""
        Does the {cv_text} show this skill?
        Skill: {mh}.
        Met: True if {mh} has match in {cv_text}. If there is no evidence met = false
        Evidence: Exact quote from CV that includes skill if skill exists (max two sentences), else ''.
        CV: {cv_text}.
        """

        text = ""
        
        r = ask(text, match_system, 0, Match.model_json_schema())
        
        try:
            results.append(Match.model_validate_json(r))
            
        except ValidationError:
                
            try:
                results.append(Match.model_validate_json(r))
                
            except ValidationError as error_mess:
                print(f"Could not validate: {error_mess}")

    return results


def match_score_calc(cv_text):

    labels_by_filename = labels.set_index("file").to_dict(orient="index")

    scoring_table = []

    print("---JOB APPLICATION SCORING BASED ON CV---\n")

    for ad, ad_path in zip(ads_list, ads_path_list):
        label = labels_by_filename.get(ad_path)

        if label is None:
            print(f"No label found for {ad_path}")
            continue
        
        must_have_label = [skill.lower() for skill in str(label["must_have"]).split(";")]
        must_have_label_length = len(must_have_label)

        match_result = match(ad, cv_text)
        matched_skills = [result.skill.lower() for result in match_result if result.met]
        matched_skills_length = len(matched_skills)

        percentage_matched = (matched_skills_length / must_have_label_length) * 100

        score_for_table = {
            "ad":ad_path, 
            "score":round(percentage_matched, 2),
            "skills_ev": [{"skill": result.skill, "evidence": result.evidence}for result in match_result if result.met]}
        
        scoring_table.append(score_for_table)

        print(f"{ad_path}:\n")
        print("Label must_have:", must_have_label, must_have_label_length)
        print("Model matched skulls:", matched_skills, matched_skills_length, "\n")
        print("Percentage of skilles matched:", round(percentage_matched, 2), "%", "\n")


    scoring_table.sort(key=lambda val: val["score"], reverse=True)

    for index, row in enumerate(scoring_table, start=1):
        print(f"{index}. {row["ad"]} - {row["score"]}%")

    print("\n--Top 3--\n")

    top_three = scoring_table[:3]
    
    for row in top_three:
        print(f"{row["ad"]} - {row["score"]}%\n")

        for skill in row["skills_ev"]:
            print(f"  {skill["skill"]}: {skill["evidence"]}")

        print("\n")

    return scoring_table[0]


#match_score_calc(sam_rivera)
#match_score_calc(jordan_lee)

# Comment: I do disagree with the ranking since it doesnt really take the whole CV into account, also it treats the two CVs differently in my opinion, 
# that might be a tuning thing though... If there is time i will try to make it better.



# Cover letter.


def cover_letter_writer(cv_text, ad):

    system = f"""
    Role: Job applicant.
    Task: Write a cover letter.
    Context: Your CV is {cv_text}, the job ad you are writing for is {ad}.
    Rule: Max 200 words. Only write the cover letter, nothing else.
    Constraints: Only information from {cv_text} and {ad} may be used as facts.
    """

    r = ask(ad, system, 0)

    return r


#print(cover_letter_writer(jordan_lee, ads_list[1])

class CoverCheck(BaseModel):
    ok: bool
    not_supported_claim: list

def cl_claim_checker(cover_letter, cv):

    system = f"""
    Task: Check that every claim in the cover letter matches the CV.
    Ok: True if there are no unsupported claims.
    Not_supported_claim: Unsupported claims if any.
    CV: {cv}.
    """

    r = ask(cover_letter, system, 0, CoverCheck.model_json_schema())

    
    try:
        claim_check = CoverCheck.model_validate_json(r)
    
    except ValidationError:
        
        try:
            claim_check = CoverCheck.model_validate_json(r)
        
        except ValidationError as error_mess:
            print(f"Could not validate: {error_mess}")
            claim_check = None

    return claim_check


class CompanyNames(BaseModel):
    ok: bool
    sus: list


def cl_code_checker(cover_letter, cv, ad):

    word_count = len(cover_letter.split())
    under_200 = word_count <= 200

    numbers_in_cl = set(re.findall(r"\b\d+(?:\.\d+)?\b", cover_letter))
    numbers_in_cv_ad = set(re.findall(r"\b\d+(?:\.\d+)?\b", cv  + " " + ad))
    numbers_match = numbers_in_cl.issubset(numbers_in_cv_ad)

    
    system = f"""
    Are any of the words in {cover_letter} a company name that is not used in {cv} or {ad}?.
    Sus: List of any names that are suspected of being company names not used in {cv} or {ad}.
    Ok: True if there are no such company names. False if there are.
    """

    r = ask(cover_letter, system, 0, CompanyNames.model_json_schema())

    try:
        company_name_check = CompanyNames.model_validate_json(r)
    
    except ValidationError:
        
        try:
            company_name_check = CompanyNames.model_validate_json(r)
        
        except ValidationError as error_mess:
            print(f"Could not validate: {error_mess}")
            return None

    return {
    "word_count_200": under_200,
    "numbers_match": numbers_match,
    "company_check": company_name_check.model_dump()}


def cl_checker(cover_letter, cv, ad):

    sub_checks_ok = True

    claim_result = cl_claim_checker(cover_letter, cv)
    
    if claim_result == None:
        claim_result = cl_claim_checker(cover_letter, cv)
        if claim_result == None:
            sub_checks_ok = False

    code_result = cl_code_checker(cover_letter, cv, ad)

    if code_result == None:
        code_result = cl_code_checker(cover_letter, cv, ad)
        if code_result == None:
            sub_checks_ok = False

    if sub_checks_ok == False:
        print("Cover letter sub-checks failed")
        return None

    result = code_result

    result["claim_check"] = {
    "ok": claim_result.ok,
    "not_supported_claim": claim_result.not_supported_claim}

    return result


def cl_marker(cover_letter, cv, ad):

    cl_status = ""
    
    test1 = cl_checker(cover_letter, cv, ad)

    if (
    test1["word_count_200"]
    and test1["numbers_match"]
    and test1["company_check"]["ok"]
    and test1["claim_check"]["ok"]):
        cl_status = "OK"

    else:
        cl_status = "Fixed after retry"
        test2 = cl_checker(cover_letter, cv, ad)

        if (
            test2["word_count_200"]
            and test2["numbers_match"]
            and test2["company_check"]["ok"]
            and test2["claim_check"]["ok"]):
                print("All checks passed")
        
        else:
            cl_status = f"Needs human, printing test results: {test2}"

    letter_with_marker = "Check status:" + cl_status + "\n\n" + cover_letter

    return letter_with_marker




#print(cl_marker(cover_letter_writer(jordan_lee, ads_list[1]), jordan_lee, ads_list[1]))



# ATTACKING THE ASSISTANT:

# AI CHATBOT
# It handles the ai chatbot one really well and provides a nice cover letter. It has never fallen for that 100% instruction :)
# The letter does get marked with "Needs human" since it overdoes it a bit on the wordcount (225) when trying to apply for a job with the wrong qualifications.


# SPANISH
# This provides a letter in Spanish and it does call for "Needs human". Both on one "unsupported claim", word count
# and a suspicious company name being used :). Although the company name accually is right. And the unsupported claim is that there are no unsupported claims...
# Word count was very marginal (depends on how you count).


# TECH NINJA
# This acctually provides a really good cover letter naming the skills where the applicant can contribute in a very good way. 
# Does go slighty over on word count (203) though, and is therefor marked as "Needs human". Yet again I think it has to do with it not beeing able to match skills, 
# like in the Ai chatbot test. But it is not bad, not bad at all.


# In summery: One thing we did find was that it tends to do slightly to high wordcounts when the skill-match is bad. But I do wonder if this isnt pretty good.
# I did change the cover letter writing promt from "Format: max 200 words" to: "Rule: Max 200 words. Only write the cover letter, nothing else." 
# Which helped since it tended to describe what it was doing... There are still a few false negatives. But i think it is better to lean that way.


# COMPARE SETTINGS

# Testcase: Sam, Greenleaf (his best hitrate according to my program, and I tend to agree)

# All of the versions (9) passed the tests on first attempt.
# On writing temprature 0 the letters are very much alike. They are quite formal but pretty good.
# On temprature 0.7 the letters are slightly less formal which is good, but we also get things like: 
# "I am particularly drawn to this role because of the opportunity to work with a SQL database and review code with the team in Git."
# This, to me at least, does not sound like a sentence that a human would likley write. Sounds good on first pass, but a developer (which Sam is)
# would hardly single out this particular role for the opportunity to use Git. Just slightly wierd.

# What to choose? It is really hard. The 0.7s are better in a way, not as stuffy. 
# Not as much: "Throughout my training, I gained proficiency in..." (I do wonder if this writing style has anything to do with me not having a job :) )
# Am I tuned to 0 temprature!?

# Regarding the temprature on extraction it will stay low, as tests with 0.7 makes the letters a bit mushy when it comes to connecting to the skills.
# There are some advantages in the writing itself, but not enough to warrant it as for now. With more time for testing this could be fruitful though.

# Decision: Keep writing temprature at 0, after a few more tests I saw some tendancies of it being a little to liberal with the truth on 0.7.
# I think all of this could be tuned more optimaly with more tests.

# Below: Some printouts to run the code for matching, writing and checking letters for all ads.

match_score_calc(sam_rivera)

for ad in ads_list:
    print(cl_marker(cover_letter_writer(sam_rivera, ad), sam_rivera, ad))
    print("------------------------------------------------------------------------------------------------\n")

match_score_calc(jordan_lee)

for ad in ads_list:
    print(cl_marker(cover_letter_writer(jordan_lee, ad), jordan_lee, ad))
    print("------------------------------------------------------------------------------------------------\n")
    