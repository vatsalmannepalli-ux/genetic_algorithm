import random
import string
import GA_functions as fp

character = string.printable
target = 'Hi person reading this'
stagnant = 0
best_score = 0

population = {
     individual:
    {"genes":''.join(random.choices(character, k = len(target))),
    "score": 0,
    "mutated": False
    } for individual in range((len(target))*10)
}


G = 0
while True:
    population = fp.scoring(population,target,character)
    best_gene = next((ind["genes"] for ind in population.values() if ind["score"] == max(ind["score"] for ind in population.values())), None)
    print(f"Generation {G}: {best_gene}")
    if any(ind["genes"] == target for ind in population.values()):
        break

    population, stagnant, best_score, triggered = fp.check(character,target,population,stagnant,best_score)
    if triggered:
        print("\n\n STAGNATION RESET \n\n")
        G += 1
        continue
    population, SCORE = fp.mate(population,target,character)
    population = fp.mutation(population,SCORE,character,target)
    G += 1

print(f"Success! Matched")

print(f"Found in Generation: {G}")


