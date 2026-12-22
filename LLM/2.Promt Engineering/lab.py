
from pathlib import Path
import ollama

MODEL = "llama3.2"
DATA = Path(__file__).parent # the folder this .py file is in
print(DATA) 


def ask(prompt, system=None, temperature=0.7):
    """Send one prompt to the model and return the answer as text."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    response = ollama.chat(model=MODEL, messages=messages, options={"temperature": temperature})
    return response.message.content



# 1.

#print(ask("Write about bikes"))

# Returns: 
# Introduction to the bicycle (short free text)
# History of Bikes (short free text)
# Types of Bikes (list)
# Components of a Bike (list)
# Benefits of Biking (list)
# Conclusion (short free text)

#print(ask("give me three short tips for how to choose a bike"))

# Returns three short tips


# 2.

#print(ask("Can I rent a bike for my 10-year-old?"))

# Returns general things to concider when renting a bike for a 10-year-old (Pretty good, but slightly repetative)


#print(ask("Can I rent a bike for my 10-year-old?", "You are a friendly support agent for Brightline Bikes, a bike rental shop. Answer in at most 2 sentences."))

# Returns a very friendly pitch with some invented stuff like "our popular "Young Explorer" model". It also assumes that it is a clerk in a physical store :)


# 3.

with open(DATA/"brightline/rental_prices.txt") as file:
    rental_prices = file.read()

#print(ask(f"how much does an e-bike costs for 3 days. ###{rental_prices}###"))

# Does the calculation correcty and even remembers the deposit and puts that total as a separate post.


# 4. 

#print(ask(f"the bike types as a bullet list. ###{rental_prices}###"))
print(ask(f"Bike type and price. Answer with one markdown table only that includes all pricing and discount information, include week price (5 days) ###{rental_prices}###"))
#print(ask(f"Name the least expensive bike type based on based price per day. ###{rental_prices}###", "Answer with only one word.", 0))