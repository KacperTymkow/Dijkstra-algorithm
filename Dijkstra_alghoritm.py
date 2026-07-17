import heapq
'''
Funkcja Dijkstra(graf, start):
    Utwórz pusty słownik odleglosci
    Utwórz pusty słownik poprzednicy
    Utwórz kolejkę priorytetową Q

    Dla każdego wierzchołka v w graf:
        odleglosci[v] = NIESKOŃCZONOŚĆ
        poprzednicy[v] = NIEZNANY
    
    odleglosci[start] = 0
    Dodaj do Q parę (0, start)  # (odległość, wierzchołek)

    Dopóki Q nie jest pusta:
        Pobierz z Q wierzchołek u o najmniejszej odległości
        
        Dla każdego sąsiada v wierzchołka u:
            # graf[u][v] to waga krawędzi między u a v
            alternatywna_droga = odleglosci[u] + waga(u, v)
            
            Jeśli alternatywna_droga < odleglosci[v]:
                odleglosci[v] = alternatywna_droga
                poprzednicy[v] = u
                Zaktualizuj/Dodaj do Q parę (alternatywna_droga, v)

    Zwróć odleglosci, poprzednicy
'''

def dijkstra(graph, source_node): # graph to nasze dystanse i lokacje, source_node punkt startowy
    distances_from_source = {node: float('inf') for node in graph} # czyli każdy dystans = inf. Stąd zaczynamy 
    distances_from_source[source_node] = 0
    previous_nodes = {node: None for node in graph} # nie odwiedziliśmy, żadnego node wcześniej
    visited = set() #jakie Node już były odwiedzone 
    to_visit =[(0, source_node)] # Lista Node, które jeszcze musimy odwiedzić. Każdy node to tuple z dystansem od Source_node i jego nazwą 

    while to_visit:
        current_distance, current_node = heapq.heappop(to_visit)

        if current_node in visited:
            continue

        for neighbor, weight in graph[current_node].items():
            if neighbor in visited:
                continue

            distance = current_distance + weight

            if distance < distances_from_source[neighbor]:
                distances_from_source[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(to_visit, (distance, neighbor))

        visited.add(current_node)

    return distances_from_source, previous_nodes


graph = {
    'A': {'B': 2, 'C': 6},
    'B': {'A': 2, 'C': 9, 'D': 5},
    'C': {'A': 6, 'B': 9, 'D': 8},
    'D': {'B': 5, 'C': 8}
}


odleglosci, poprzednicy = dijkstra(graph, 'A')

print("Najkrótsze odległości od punktu A:")
print(odleglosci)
print("\nPoprzednicy w ścieżce:")
print(poprzednicy)


# SHORT VERSION

def dijkstra_short(graph, start):
    dist = {start: 0}
    queue = [(0, start)]  # (odległość, wierzchołek)
    
    while queue:
        d, u = heapq.heappop(queue)
        # Jeśli znaleźliśmy już krótszą drogę do 'u', ignorujemy tę przestarzałą z kolejki
        if d > dist.get(u, float('inf')): continue
        
        for v, weight in graph[u].items():
            if d + weight < dist.get(v, float('inf')):
                dist[v] = d + weight
                heapq.heappush(queue, (dist[v], v))
                
    return dist  # Zwraca słownik z najkrótszymi dystansami

# Biblioteka

import networkx as nx

# 1. Tworzymy obiekt grafu w NetworkX bezpośrednio z Twojego słownika
G = nx.Graph(graph)

# 2. Jedno wywołanie: podajesz graf i punkt startowy
odleglosci, sciezki = nx.single_source_dijkstra(G, source='A')

print("Najkrótsze drogi:", odleglosci)
print("Konkretne ścieżki:", sciezki)
'''
Praktycznie: Jeśli masz gigantyczny graf (np. miliony miast i dróg),używa się biblioteki SciPy (scipy.sparse.csgraph.dijkstra).
Jest ona napisana w języku C i działa setki razy szybciej niż jakikolwiek kod napisany czysto w Pythonie.
'''