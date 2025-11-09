planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']



print(sorted(planets, reverse=True))                        # -> ['Earth', 'Jupiter', 'Mars', 'Mercury', 'Neptune', 'Saturn', 'Uranus', 'Venus']

print(sorted(planets, key=len))

print(sorted(planets, key=lambda x: x[-1]))       

print([ (p, p[-1]) for p in planets ])   

multiplicands = (2, 2, 2, 3, 3, 5)
product = 1
for mult in multiplicands:
    product = product * mult


print(product)


squares = [n**3 for n in range(10)]

print(squares)

# str.upper() returns an all-caps version of a string
loud_short_planets = [planet.upper() + '!' for planet in planets if len(planet) < 6]
print(loud_short_planets)  # -> ['MERCURY!', 'VENUS!', 'MARS!']

planets_with_initial = [(planet, planet[-1]) for planet in planets ]
print(planets_with_initial)