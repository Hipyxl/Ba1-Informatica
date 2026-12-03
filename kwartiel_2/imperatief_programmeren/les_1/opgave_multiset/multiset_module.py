type Multiset = dict[str,int]

def create_empty() -> Multiset:
    '''
    Maakt een nieuwe, lege multiset aan.

    Een multiset wordt voorgesteld als een dictionary waarbij elke sleutel
    een element is en de bijhorende waarde het aantal keer dat het voorkomt.

    Returns:
    Multiset: Een lege multiset
    '''
    return {}

def add(multiset: Multiset, element: str) -> Multiset:
    '''
    Voegt één keer het gegeven element toe aan de multiset.

    Als het element al in de multiset zit, wordt het aantal met 1 verhoogd.
    Anders wordt het element toegevoegd met aantal 1.

    Parameters:
    multiset (Multiset): De gegeven multiset
    element (str): Het element dat toegevoegd wordt

    Returns:
    Multiset: De aangepaste multiset
    '''
    if element in multiset:
        multiset[element] += 1
    else:
        multiset[element] = 1
    return multiset

def remove(multiset: Multiset, element: str, aantal:int = 0) -> Multiset:
    '''
    Verwijdert het gegeven element een aantal keer uit de multiset.

    Het aantal van het element wordt verlaagd met het gegeven aantal.
    Als het aantal daardoor 0 of kleiner wordt, wordt het element
    volledig uit de multiset verwijderd.

    Parameters:
    multiset (Multiset): De gegeven multiset
    element (str): Het element dat verwijderd wordt
    aantal (int): Hoeveel keer het element verwijderd wordt

    Returns:
    Multiset: De aangepaste multiset
    '''
    if element in multiset:
        multiset[element] -= aantal
    if multiset[element] <= 0:
        del multiset[element]
    return multiset

def count(multiset: Multiset, element: str):
    '''
    Geeft terug hoeveel keer het gegeven element in de multiset voorkomt.

    Parameters:
    multiset (Multiset): De gegeven multiset
    element (str): Het element dat geteld wordt

    Returns:
    int: Het aantal keer dat het element voorkomt, 0 als het er niet in zit
    '''
    if element in multiset:
        return multiset[element]
    return 0

def contains(multiset: Multiset, element: str) -> bool:
    '''
    Controleert of het gegeven element in de multiset zit.

    Parameters:
    multiset (Multiset): De gegeven multiset
    element (str): Het element dat gezocht wordt

    Returns:
    bool: True als het element minstens één keer voorkomt, anders False
    '''
    return element in multiset

def size(multiset: Multiset) -> int:
    '''
    Geeft het totaal aantal elementen in de multiset terug.

    Elk element telt zo vaak mee als het voorkomt, dus dubbele
    elementen worden meegeteld.

    Parameters:
    multiset (Multiset): De gegeven multiset

    Returns:
    int: De som van alle aantallen in de multiset
    '''
    totaal = 0
    for element in multiset:
        totaal += multiset[element]
    return totaal

def elements(multiset: Multiset) -> list:
    '''
    Geeft een lijst terug met alle verschillende elementen van de multiset.

    Elk element komt maar één keer in de lijst voor, ongeacht
    hoe vaak het in de multiset zit.

    Parameters:
    multiset (Multiset): De gegeven multiset

    Returns:
    list: De lijst met de unieke elementen
    '''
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
