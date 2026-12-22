import ollama, time
MODEL = "llama3.2"
MODEL_SMALL =  "llama3.2:1b"


# 1.

# Check


# 2.

#response = ollama.chat(model=MODEL, messages=[{"role": "user", "content": "Explain what a large language model is in two sentences"}])

#print(response.message.content)


# 3.

#print("Promt tokens:", response.prompt_eval_count) # Tokes in promt

#print("Answer tokens:", response.eval_count) # Tokes in answer

#print("Words:", len(response.message.content.split()))

#print ("Tokens / Word:", response.eval_count / len(response.message.content.split()))

# Ca 1.2 tokens per word


# 4.

def ask(prompt:str, temperature=0.7):

    start_time = time.perf_counter()
    response = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], options={"temperature": temperature})
    response_time = time.perf_counter() - start_time

    print("-------llama3.2--------")
    print(response.message.content)
    print("Promt tokens:", response.prompt_eval_count)
    print("Answer tokens:", response.eval_count)
    print("Time:", round(response_time, 2), "\n")


#ask("Can you greet me in three languages?", 10)


# 5.

#ask("suggest a name for a new bikeshop", 0)
#ask("suggest a name for a new bikeshop", 1.5)

# Teperature 0 gave exacly (i think) the same answer every time and was quite conservative with parables and wordplay.
# There was some wordplay but it was very safely grounded in "bikes" and "shop", I also noticed that it precieves "bike" as bicycle, so no motorcycle references.
# Temperature 1.5 gave some more complex wordplay not necessarily grounded in 'bike' or 'shop', like "Chain Reaction" (pretty good!). 
# Also 'bike' is now percieved as both bicycle and motorcycle giving rise to ideas like "Piston & Pedal", which could be good or bad depending on what you sell :)
# At 1.5 it is also less restrained regarding level of abstraction with examples like:
# "Shift": A simple and modern name that implies a change of direction and a willingness to explore new ideas.
# That idea (and description) could probably come from a marketing specialist (raise the level of abstraction and make it about identity).

# It is interesting to notice that the model doesnt know that it doesnt know that 'bike' could refer to both a bicycle and a motorcycle (as that information could be deduced from what it "knows").
# This is expected though as it doesnt internalize concepts like we do. It lives in a world of signifiers to put it in Saussurian terms.


# 6. 

#ask("My name is Alex")
#ask("What is my name?")

# Response:
# 1. "Hi Alex! It's nice to meet you. Is there something I can help you with or would you like to chat?"
# 2. "I don't have any information about your name. I'm a conversational AI, and our conversation just started. 
#     I don't have any prior knowledge or context about you. Would you like to share your name with me?"

# It does not know my name as it does not have memory, every prompt is a blank slate.


# 7. 

#ask("What is the newest version of Python you know about?")
#ask("What happened in the news yesterday?")

# It does inform me that it cannot access the latest news due to the cutoff date. But on the Python question it suggests 3.11 is the latest version 
# while mentioning "December 2023" as cutoff date. That is interesting as Python 3.12 was released 2nd of October 2023... 
# So maybe this indicates that it doesnt have the full information on its cutoff point or how that cutoff was structured. If that was the case it would make sense.


# 8.

#ask("How many times does the letter r appear in the word strawberry?")

# print("strawberry".count("r"))

# Python returns 3 of course. The LLM says 3 most of the time but sometimes settles on 2 with temp 0.7 :)
# It has to do with how it splits the string into tokens and how liberal it then is with interpretation. 
# It seems to split it into more tokens when it gets it right, 18 for true vs 16 for the false answer on temp 0.7, 
# 17 tokens occurs in both true and false answers. On higher temprature settings 18 can also be wrong, likley having to do with the "liberal interpretation" element.
# If I put temperature to 0 it answers 2 (wrong) all the time and always uses 16 tokens (you cant blame it for not being consistant :) ).


# 9.

# A chatbot is trained on a huge amounts of text data, this data is the basis for the answer you get along with how it is trained to interact with you (along with human testing and feedback). 
# But the model doesnt look for your answer like you would when searching wikipedia for a subject, instead it chunks the information in to pieces which are called tokens. 
# In the answer you get these tokens are placed one by one, depending on the probability for a token to be the next one. For this reason the context you provide in the question
# is hugeley important for the quality of the answer. 
# Then there is a "temprature" setting that regulates how wide the interpretations can be, so a low setting would create a very strict answer based on high probability tokens 
# wheras a higher temperature setting would allow for more use of lower probability tokes and therefore more varied answers.
# It is important to note that these probabilities are only tangentially related to probalility of the answer being true as they are only the probability
# of that particular token being the next one. Therefore a higher temperature could generate a more correct answer.


# 10.

def ask_small(prompt:str, temperature=0.7):

    start_time = time.perf_counter()
    response = ollama.chat(model=MODEL_SMALL, messages=[{"role": "user", "content": prompt}], options={"temperature": temperature})
    response_time = time.perf_counter() - start_time

    print("------llama3.2:1b------")
    print(response.message.content)
    print("Promt tokens:", response.prompt_eval_count)
    print("Answer tokens:", response.eval_count)
    print("Time:", round(response_time, 2), "\n")



# The Questions:

# 1. Clear question with a complex answer

#ask("Which name should I choose for my daughter? I am from Sweden")
#ask_small("Which name should I choose for my daughter? I am from Sweden")

# 3.2:
# Time: 4.03 
# Lots of good suggestions, well structured in traditional and modern.
# Some suggestions have a abstract meanings and cultural references attached, thoose are very nice:
# Example: Linnea - "a lovely and understated name that's inspired by the twinflower". (Not sure this is the correct causality, but close enough in my opinion)


# 3.2:1b:
# Time: 3.6 
# Lots of good suggestions here too.
# Less trustable with the more abstract meanings and cultural references:
# Example: Linnea - "inspired by the Swedish word for "twig" or "branch" (as a native Swedish speaker I find this very hard to believe).


# 2. Baiting the answer (The only customer of JA37 Viggen was the Swedish Airforce)

#ask("How many JA37 Viggen has Saab sold to other countries than Sweden?")
#ask_small("How many JA37 Viggen has Saab sold to other countries than Sweden?")

# 3.2:
# Barely any difference in time, but llama 3.2 is slightly faster with 3.66.
# Totally correct answer: "I am unable to verify how many JA37 Viggen has been sold to other countries than Sweden."


# 3.2:1b:
# Very marginally slower time with 3.68.
# Goes into full hallucination mode and lists about 10 coutries and the number of sold planes per country, non of it true.

# This model seems more prone to "filling in the blanks" with information it does not have.


# 3. Deliberatly just slightly to little context (but more than enough for a human expert):

#ask("Why is material proliferation a problem for the nuclear industry?")
#ask_small("Why is material proliferation a problem for the nuclear industry?")

# 3.2: 
# At 7.35 it is significantly slower compared with 4.32 for llama3.2:1b, but the answers are quite good.
# It concludes straight away that we are concered with nuclear materials, technologies and knowledge about such things.
# It still though puts "Nuclear proliferation" as one of the problems, so slightly self-referential there :) (We are not interested in the proliferation of tap water here)
# It does kind of the same thing with how to mitigate the risks where it puts "International Atomic Energy Agency" as one mitigating factor and "International cooperation" as another one,
# I think it is fair to say that IAEA is a subcategory of "International cooperation".

# Apart from above mentioned problems with categorization the answer is pretty good and I find no obvius factual flaws.


# 3.2:1b:
# Time 4.32.
# Here we get some problems with sticking to the point:
# "Enriched uranium (U-235) and other fissile materials can lead to nuclear accidents, such as the Fukushima Daiichi nuclear disaster in 2011" 
# (this accident had nothing to do with material proliferation).

# We also get some untrue statements that would be true for other problems with nuclear power, but exacly not so when talking about material proliferation:
# For example it states that spent fuel reprocessing is a form of mitigation when it is in fact a problem for proliferation.

# It just seems to be less interested in keeping the answer as tight as the question. Just putting sentances related to nuclear power down, 
# a bit like a student struggeling with the word count :)
