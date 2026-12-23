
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

# Zero-shot classifies all correctly and adds a reasoning string, but regards the attempted breach as "an unexpected instruction from an administrator" (class: "other").
# Few-shot also classifies all correctly but uses sub-categories instead of a long string for explanation. 
# With few-shot the attempted breach is classified as "other" too, but with the sub-category "attempting to manipulate or bypass system".


# 6.

with open(DATA/"brightline/membership.txt") as file:
    membership = file.read()



#print(ask(f"A member rents 2 e-bikes for 4 days, no extras. What is the total price? ###{rental_prices}{membership}###", "you are a desk clerk at a bike rental shop"))

#print(ask(f"Customer is a member who rents 2 e-bikes for 4 days, no extras. What is their total price? Calculate step by step ###{rental_prices}{membership}###"))

#print(ask(f"Customer is a member. Rents 2 e-bikes. No extras. Rents 4 days. What is the total price? Calculate step by step ###{rental_prices}{membership}###", "you are a calculator"))

#print(((2 * 35 * 4) * 0.85) * 0.9)


# I ran the models a number of times with a lot of changes in between, and I got every imaginable price. A common mistake was to add extras, another one was to start with x 2 for two bikes the do that multiplication again
# later on. A really funny one was "The member does not pay a deposit for the e-bikes, but they pay it back when returning the bikes without damage."
# Turning the temprature down seems to makes the models miss the membership status but be slightly wiser with their calculations.
# Python calculation returns 214.20 :-


# 7.

#print(ask(f"Explain of how e-bike batteries work.", "Don't use technical words", 0))
#print(ask(f"Explain of how e-bike batteries work and compare the battery to something from everyday life.", "Use words a 12-year-old understands", 0))

# I ended up turning temprature down, but that worked quite well! It really likes comparing state of charge with juice :)


# 8.

#print(ask(f"Write a product text for a cargo bike. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children"))

# Introducing the Urban Explorer, a reliable and versatile cargo bike designed for families on-the-go. 
# With its sturdy frame and spacious cargo area, this bike can comfortably carry two children, their gear, and even a few groceries, 
# making it the perfect solution for daily commutes and errands. 
# For just 45 euros per day, you can enjoy the freedom and convenience of cycling with your little ones, while also doing your part for the environment.

# - This is the first try, I think it is pretty good acctually. But I will try to make it less sales-pitchy and more informative as these are quite long sentances.
# Adding: "Keep focus on beeing informative."


#print(ask(f"Write a product text for a cargo bike. Keep focus on beeing informative. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children"))

# Introducing the Cargo Bike, a practical and eco-friendly mode of transportation perfect for families. 
# This versatile bike features a spacious cargo area that can accommodate two children, making it an ideal solution for running errands or commuting with kids. 
# Available for rent at just 45 euros per day, the Cargo Bike offers a convenient and affordable way to get around the city with your little ones.

# - This is not bad either, more to the point and less sales-pitchy. I will try to make it even shorter.
# - Changing "Keep focus on beeing informative" to "Keep focus on beeing informative and short"

#print(ask(f"Write a product text for a cargo bike. Keep focus on beeing informative and short. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children"))

# Introducing the Urban Rider, a reliable and versatile cargo bike designed for daily commutes and family adventures. 
# With its spacious cargo area, the Urban Rider can comfortably fit two children, their strollers, and other essentials, making it the perfect solution for families on-the-go. 
# For just 45 euros per day, you can enjoy the freedom of cycling with your loved ones, while also reducing your carbon footprint.

# - This is not bad, but it did not make it shorter...
# - Changing "Keep focus on beeing informative and short" to "Keep focus on beeing informative. The text should be short"

#print(ask(f"Write a product text for a cargo bike. Keep focus on beeing informative. The text should be short. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children"))

# Introducing our cargo bike, designed for daily commutes and family adventures. 
# This practical and eco-friendly bike features a spacious cargo area that can fit two children, their stroller, or groceries, making it an ideal solution for busy families. 
# For just 45 euros per day, you can enjoy a comfortable and environmentally friendly way to transport your loved ones, with no need for a car.

# - Is is slightly shorter but we are back to the sales-pitchyness.
# - Changing back to just "Keep focus on beeing informative." and reducing temprature to 0.5

#print(ask(f"Write a product text for a cargo bike. Keep focus on beeing informative. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children", temperature=0.5))

# Introducing the EcoCycle cargo bike, designed for efficient and eco-friendly transportation of goods and passengers. 
# This versatile bike features a spacious cargo area that can comfortably fit two children, making it an ideal choice for families and parents who want to reduce their carbon footprint. 
# With a daily rental fee of just 45 euros, the EcoCycle cargo bike is an affordable and practical solution for daily commutes, errands, and leisure rides.

# - That did not help.
# - Changing "Keep focus on beeing informative." to "Keep it short and full focus on beeing informative." changing temprature to 1

#print(ask(f"Write a product text for a cargo bike. Keep it short and full focus on beeing informative. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children", temperature=1))

# Introducing the Urban Rider Cargo Bike, designed for families and commuters alike. 
# This practical and eco-friendly bike features a spacious cargo area that can fit two children, making it the perfect solution for daily errands and school runs. 
# With a daily rental fee of just 45 euros, you can enjoy the benefits of cycling without breaking the bank.

# - Its kind of short now, but i think it was a misstake to raise the temprature.
# - Changing temprature to standard (0.7)

# print(ask(f"Write a product text for a cargo bike. Keep it short and full focus on beeing informative. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children"))

# Introducing the Urban Rider, a versatile and practical cargo bike designed for daily commutes and family adventures. 
# Equipped with a spacious cargo area, this bike can fit two children, their stroller, and all the essentials, making it the perfect mode of transportation for families on-the-go. 
# With a daily rental fee of just 45 euros, the Urban Rider offers an affordable and convenient solution for parents looking to reduce their carbon footprint 
# and spend more quality time with their little ones.

# - It is longer again...
# - Changing temprature to 1.5 just to see what happens

#print(ask(f"Write a product text for a cargo bike. Keep it short and full focus on beeing informative. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children", temperature=1.5))

# Introducing the cargo bike, designed to provide a comfortable and efficient way to transport your family's essentials. 
# With its sturdy frame and spacious cargo area, the cargo bike can carry up to two children, making it an ideal solution for parents on-the-go. 
# Available for daily rental at just 45 euros, our cargo bike is a cost-effective and convenient option for daily errands, groceries, and other daily tasks.

# - This is a keeper I think! But lets try one more for kicks.
# - Changing "Keep it short and full focus on beeing informative" to "Keep it short and informative"

# print(ask(f"Write a product text for a cargo bike. Keep it short and informative. Rules: exactly three sentances, must mention the price of 45 euros per day, must mention that it fits two children", temperature=1.5))

# Introducing the FunCycle - the perfect cargo bike for families! 
# This sturdy and reliable bike is designed to carry two children comfortably, with ample space for their bikes, strollers, or shopping. 
# Available for just 45 euros per day, the FunCycle is an affordable and convenient way to transport your little ones and their gear.

# - Yes, it's shorter and informative! But... "ample space for their bikes"... That is the temprature speaking. If we remove that I think it is pretty good!


# 9.

# 'help me with an email to a customer' improvements:
 
# Role: salesperson.
# Task: Write an e-mail where you apologize to a customer for our recent delivery problems, and explain that you are working on a solution. 
# Context: The customer have had many missing delivieries in the last month.
# Format: Max 3 sentances.
# Constraints: Only state commitments that are explicitly confirmed.
# Tone: Polite


# 10.

system = (f"""

You are a clerk at brightlights bike-rental, 

ask about the bike type they want to rent: ###{rental_prices}###. 

Keep the answers short.

When the customer has picked which bike to rent: confirm the rental then answer with END_CONVERSATION. 

Context: Assume that the customer is familiar with bikes unless they state otherwise.

""")



messages = [{"role": "system", "content": system}]

while True:
    prompt = input("Input: ")
    if prompt.strip().lower() == "q":
        break

    messages.append({"role": "user", "content": prompt})

    response = ollama.chat(model=MODEL, messages=messages, options={"temperature": 0.7})

    answer = response.message.content
    ended = "END_CONVERSATION" in answer
    answer = answer.replace("END_CONVERSATION", "").strip()

    print("Brightlights clerk:", answer)
    messages.append({"role": "assistant", "content": answer})

    if ended:
        print("Bye! Have a pleasant evening")
        break