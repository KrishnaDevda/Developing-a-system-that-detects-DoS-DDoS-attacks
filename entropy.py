import math
from collections import Counter

def calculate_entropy(ip_list):
    total = len(ip_list)
    freq = Counter(ip_list)

    entropy = 0
    for count in freq.values():
        p = count / total
        entropy -= p * math.log2(p)

    return entropy