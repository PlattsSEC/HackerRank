# HERE IT GOES. REALLY BAD I KNOW BUT FUCK IT

def sieve(n):
    is_prime = [True]*(n+1)
    is_prime[0] = False
    is_prime[1] = False
    for i in xrange(2,int(n**0.5) + 1):
        if is_prime[i]:
            for j in xrange(i*i,n+1,i):
                is_prime[j] = False
    return [x for x in xrange(2,n+1) if is_prime[x]]

primes = sieve(40000)

# FINALLY OVER

N,Q = map(int,raw_input().split())
A,B = [[] for i in xrange(Q+1)],[[] for j in xrange(Q+1)]
stack = map(int,raw_input().split())
for i in xrange(1,Q+1):
    while stack:
        value = stack.pop()
        if value % primes[i-1] == 0:
            B[i].append(value)
        else:
            A[i].append(value)
    stack = A[i]

for i in B:
    while i:
        print i.pop()
for j in A:
    while j:
        print j.pop()