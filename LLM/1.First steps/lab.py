import ollama
MODEL = "llama3.2"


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
    response = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], options={"temperature": temperature})
    print(response.message.content)
    print("Promt tokens:", response.prompt_eval_count)
    print("Answer tokens:", response.eval_count)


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

#ask("How many times does the letter r appear in the word strawberry?", 0)

# print("strawberry".count("r"))

# Python returns 3 of course. The LLM says 3 most of the time but sometimes settles on 2 :)
# It has to do with how it splits the string into tokens. It seems to split it into more tokens when it gets it right, 18 for true vs 16 for the false answer, 
# 17 tokens occurs in both true and false answers. On higher temprature settings 18 can be wrong also.
# If i put temperature to 0 it answers 2 (wrong) all the time and always uses 16 tokens.


# 9.

