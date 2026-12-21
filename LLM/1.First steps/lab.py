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