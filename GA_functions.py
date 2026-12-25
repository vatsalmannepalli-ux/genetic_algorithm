import math as m
import random

def scoring (population,target,character):
    
    seen = set()
    for individual in population.values():
        score = 0
        gene = individual["genes"]
        k = 0
        for letter in gene:
            if gene[k] == target[k]:
                k += 1
                score += 1
            else:
                k += 1
        maybe = (score/(len(target)))

        if gene not in seen:
            individual["score"] = maybe
            seen.add(gene)
        else:
            gene = list(gene)
            posi = [random.choice(range(len(gene))) for k in range(1)]
            for pos in posi:
                gene[pos] = random.choice(character)
            k = 0
            score = 0
            for letter in gene:
                if gene[k] == target[k]:
                    k += 1
                    score += 1
                else:
                    k += 1
            maybe = (score/(len(target)))
            individual["genes"] = ''.join(gene)
            individual["score"] = maybe          

    return population

def mate (population, target, character):
    
    new_population = {
     individual:
    {"genes":'',
    "score": 0,
    "mutated": False
    } for individual in range(len(population))
}
    
    weights = [(m.exp(individual["score"] * 10)-1)  for individual in population.values()] 
    SCORE = sum([individual["score"] for individual in population.values()]) 
    ind = 10
    gene_list = [individual["genes"] for individual in population.values()]
    top_scores = sorted(population.values(), key = lambda ind: ind["score"], reverse = True)[:6]
    low_scores = sorted(population.values(), key = lambda ind: ind["score"], reverse = False)[:4]
    best_list = [ind["genes"] for ind in top_scores]
    low_list = [ind["genes"] for ind in low_scores]

    e = 0
    for elites in best_list + low_list:
        new_population[e]["genes"] = elites
        e += 1


    while ind <= (len(population) -1):
        parent1 = random.choices(gene_list, weights, k = 1)[0]
        parent2 = random.choices(gene_list, weights, k = 1)[0]
    
        midpoint = random.randrange(len(target))
        child = parent1[:midpoint] + parent2[midpoint:]
        clone = list(child)
        j = random.choice(range(len(clone)))
        clone[j] = random.choice(character)
        if child[j] == target[j]:
            new_population[ind]["genes"] = child
        else:
            new_population[ind]["genes"] = ''.join(clone)

        ind += 1
    population = new_population
    return population, SCORE
            
def mutation(population,SCORE,character,target):
    
    threshold = .9
    average_score = (SCORE)/len(population)
    wrong = len(target) * (1 - average_score)
    decay = 1 / m.exp((len(target)) * 0.015) + 2
    squish = round(((((wrong)-1)*m.exp((-decay)*average_score*6)+1)))

    top_scores = sorted(population.values(), key = lambda ind: ind["score"], reverse = True)[:3]
    best_list = [ind["genes"] for ind in top_scores]
    a = 0
    for DNA in best_list:
        population[a]["genes"] = DNA
        a += 1



    while a <= (len(population)-1):
        genes = list(population[a]["genes"])
        chance = random.random() <= threshold
        if chance:
            population[a]["mutated"] = True 
            chosen_ones = random.sample(range(len(genes)), k = squish)
            for position in chosen_ones:
                genes[position] = random.choice(character)
            population[a]["genes"] = ''.join(genes)
            a += 1
        else:
            population[a]["mutated"] = False
            a += 1

    return population

            


def check (character,target,population,stagnant,best_score): 
    triggered = False
    SCORE = sum([individual["score"] for individual in population.values()]) 

    #if same score after 50 gens save top 10 scores into new population and randomize rest
    average_score = (SCORE)/len(population)
    if average_score > best_score + 0.00005:
        best_score = average_score
        stagnant = 0
    else:
        stagnant += 1

    if stagnant == 50:
        new_population = {
             individual:
            {"genes":'',
            "score": 0,
            "mutated": False
            } for individual in range(len(population))
        }
        top_scores = sorted(population.values(), key = lambda ind: ind["score"], reverse = True)[:1]
        best_list = [ind["genes"] for ind in top_scores]
        a = 0
        while a <= (len(population) - 1):
            best = best_list[0]
            posi = [x for x in range(len(target)) if best[x] != target[x]]
            best = list(best)
            gene = best.copy()
            L = random.sample(range(len(target)), k=min(5,len(target)))
            position = random.choice(posi)
            gene[position] = random.choice(character)
            for l in L:
                gene[l] = random.choice(character)
            new_population[a]["genes"] = ''.join(gene)
            a += 1
        stagnant = 0
        best_score = 0
        population = new_population
        triggered = True
    return population, stagnant, best_score, triggered



    

    




