import math, random

def distance(a,b):
    radius=6371.0
    lat1,lon1,lat2,lon2=map(math.radians,[a["lat"],a["lng"],b["lat"],b["lng"]])
    dlat,dlon=lat2-lat1,lon2-lon1
    h=math.sin(dlat/2)**2+math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return 2*radius*math.asin(math.sqrt(h))

def cost(route):
    return sum(distance(route[i],route[i+1]) for i in range(len(route)-1))

def optimize_route(points, population_size=50, generations=100):
    random.seed(7)
    start, stops = points[0], points[1:]
    if len(stops)==1:
        best=[start]+stops
    else:
        population=[]
        for _ in range(population_size):
            candidate=stops[:]; random.shuffle(candidate); population.append(candidate)
        fitness=lambda ind: 1/(1+cost([start]+ind))
        for _ in range(generations):
            population.sort(key=fitness,reverse=True)
            new=population[:4]
            while len(new)<population_size:
                child=population[random.randrange(min(12,len(population)))][:]
                if len(child)>1 and random.random()<.85:
                    i,j=random.sample(range(len(child)),2); child[i],child[j]=child[j],child[i]
                new.append(child)
            population=new
        best=[start]+max(population,key=fitness)
    return {"route":[{"id":p["id"],"name":p["name"],"lat":p["lat"],"lng":p["lng"],"fill":p["fill"]} for p in best],
            "total_distance_km":round(cost(best),2),"method":f"Genetic Algorithm ({generations} generations)",
            "note":"Sample coordinates are illustrative, not verified municipal locations."}
