type Multiset = dict[str,int]

def create_empty() -> Multiset:
    return {}

def add(multiset: Multiset, element: str) -> Multiset:
    if element in multiset:
        multiset[element] += 1
    else:
        multiset[element] = 1
    return multiset

def remove(multiset: Multiset, element: str, aantal:int = 0) -> Multiset:
    if element in multiset:
        multiset[element] -= aantal
    if multiset[element] <= 0:
        del multiset[element]
    return multiset

def count(multiset: Multiset, element: str):
    if element in multiset:
        return multiset[element]
    return 0

def contains(multiset: Multiset, element: str) -> bool:
    return element in multiset

def size(multiset: Multiset) -> int:
    totaal = 0
    for element in multiset:
        totaal += multiset[element]
    return totaal

def elements(multiset: Multiset) -> list:
    lijst = []
    for element in multiset:
        if element not in lijst:
            lijst.append(element)
    return lijst

def most_common(multiset:Multiset, aantal:int = 1) -> list:
    '''
    Geeft voor de gegeven multiset de meest voorkomende elementen terug.

    Voor de gegegeven multiset geven we een lijst terug met 
    daarin de meest voorkomende elementen in aflopende vologorde.

    Parameters:
    multiset (Multiset): De gegeven multiset
    aantal (int): Het top aantal elementen dat gevraagd wordt

    Returns:
    list: De lijst in aflopende volgorde van meest voorkomend tot minst voor de top aantal

    Raises:
    Als twee elementen evenveel voorkomen wordt er maar één van teruggegeven
    '''
    lijst = []
    elementen = elements(multiset)
    while len(lijst) < aantal:
        grootste = None
        grootste_aantal = 0
        for element in elementen:
            if count(multiset, element) > grootste_aantal:
                grootste = element
                grootste_aantal = count(multiset, element)
        lijst.append(grootste)
        elementen.remove(grootste)
    return lijst