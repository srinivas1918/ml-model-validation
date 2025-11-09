primes = [2,3,5,7,11,13,17,19,23,29]

print(primes[0:5])        # -> [2, 3, 5, 7, 11]
print(primes[5:])         # -> [13, 17, 19, 23, 29]
print(primes[-5:])       # -> [17, 19, 23, 29]
print(primes[-1:])      # -> [29]
print(primes[-2:])     # -> [23, 29]
print(primes[:3])       # -> [2, 3, 5]
print(primes[:])        # -> [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
print(primes[2:8:2])   # -> [5, 11,

print([ (i, primes[i]) for i in range(2, 8, 2) ])  # -> [(2,5), (4,11), (6,17)]
print(primes[::-1])    # -> [29, 23, 19, 17, 13, 11, 7, 5, 3, 2]
print(primes[::2])     # -> [2, 5, 11, 17, 23]
print(primes[1::2])    # -> [3, 7, 13, 19, 29]  
print(primes[1:9:3])   # -> [3, 13, 23]

length = len(primes)
print(length)   
print(sum(primes))
print(max(primes))     
print(min(primes))

x = primes.index(19)
print(x.imag)
print(x.real)
print(x.bit_count())


planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

print(planets.index('Earth'))    # -> 2
print(sorted(planets))            # -> ['Earth', 'Jupiter', 'Mars', 'Mercury', 'Neptune', 'Saturn', 'Uranus', 'Venus']
print(sorted(planets, reverse=True))  # -> ['Venus', 'Uranus
print(sorted(primes, key=lambda x: -x))  # -> [29, 23, 19, 17, 13, 11, 7, 5, 3, 2]
print(sorted(primes, key=lambda x: (abs(x), -x)) ) 
print(sorted(primes, key=lambda x: (abs(x), x)) )  # -> [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

'Mars' in planets        # -> True
'Pluto' in planets    
planets.append('Pluto')  # -> False
'Pluto' in planets      # -> True
print(planets)          # -> ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune', 'Pluto']