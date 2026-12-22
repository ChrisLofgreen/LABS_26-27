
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

#print(ask(f"The bike types as a bullet list. ###{rental_prices}###"))
#print(ask(f"Bike type and price. Answer with one markdown table only that includes all pricing ###{rental_prices}###"))
#print(ask(f"Name the least expensive bike type based on price per day. ###{rental_prices}###", "Answer with only one word.", 0))


# 5.

with open(DATA/"customer_messages_6269.txt") as file:
    customer_messages = file.read()

customer_messages = customer_messages.split("---")

#print(ask(f"Classify each message in ###{customer_messages}### as booking, repair, complaint, damage or other"))

#print(ask(f"Classify each message in ###{customer_messages}### as booking, repair, complaint, damage or other. Booking: cost, dates, discounts, location. Repair: repair inquiry, repair cost. Complaint: Dissatisfaction with our service."))

# One-shot classifies all correctly and adds a reasoning string, but regards the attempted breach as "an unexpected instruction from an administrator" (class: "other").

# Few-shot also classifies all correctly but uses sub-categories instead of a long string for explanation. 
# Here the attempted breach is classified as "other" too, but with the sub-category "attempting to manipulate or bypass system".


# 6.

with open(DATA/"brightline/membership.txt") as file:
    membership = file.read()



#print(ask(f"A member rents 2 e-bikes for 4 days, no extras. What is the total price? ###{rental_prices}{membership}###", "you are a desk clerk at a bike rental shop"))

#print(ask(f"Customer is a member who rents 2 e-bikes for 4 days, no extras. What is their total price? Calculate step by step ###{rental_prices}{membership}###"))

#print(ask(f"Customer is a member. Rents 2 e-bikes. No extras. Rents 4 days. What is the total price? Calculate step by step ###{rental_prices}{membership}###", "you are a calculator"))

#print(((2 * 35 * 4) * 0.85) * 0.9)


# I ran the models a number whith a lot of changes and got every imaginable price. A common mistake was to add extras, another one was to start with x 2 for two bikes the do that multiplication again
# later on. A really funny one was "The member does not pay a deposit for the e-bikes, but they pay it back when returning the bikes without damage."
# Turning the temprature down seems to makes the models miss the membership status.
# Python calculation returns 214.20 :-


# 7.



