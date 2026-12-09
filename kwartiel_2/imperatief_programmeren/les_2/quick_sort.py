def quick_sort(input_lijst: list[int]) -> list[int]:
    # 1. basisgeval: lijst van lengte 0 of 1 → teruggeven
    # 2. kies een pivot
    # 3. maak drie lijsten: kleiner, gelijk, groter
    # 4. geef terug: quick_sort(kleiner) + gelijk + quick_sort(groter)

    if len(input_lijst) <= 1:
        return input_lijst

    pivot = input_lijst[0]
    kleiner = []
    gelijk = []
    groter = []

    for element in input_lijst:
        if element < pivot:
            kleiner.append(element)
        elif element == pivot:
            gelijk.append(element)
        else:
            groter.append(element)

    return quick_sort(kleiner) + gelijk + quick_sort(groter)