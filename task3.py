import networkx as nx
import heapq

def create_weighted_kyiv_metro_graph():
    G = nx.Graph()
    
    TRAVEL_TIME = 2
    TRANSFER_TIME = 5
    
    red_line = [
        "Академмістечко", "Житомирська", "Святошин", "Нивки", "Берестейська",
        "Шулявська", "Політехнічний інститут", "Вокзальна", "Університет",
        "Театральна", "Хрещатик", "Арсенальна", "Дніпро", "Гідропарк",
        "Лівобережна", "Дарниця", "Чернігівська", "Лісова"
    ]
    
    blue_line = [
        "Героїв Дніпра", "Мінська", "Оболонь", "Почайна", "Тараса Шевченка",
        "Контрактова площа", "Поштова площа", "Майдан Незалежності",
        "Площа Льва Толстого", "Олімпійська", "Палац \"Україна\"",
        "Либідська", "Деміївська", "Голосіївська", "Васильківська",
        "Виставковий центр", "Іподром", "Теремки"
    ]
    
    green_line = [
        "Сирець", "Дорогожичі", "Лук'янівська", "Золоті ворота",
        "Палац спорту", "Кловська", "Печерська", "Дружби народів",
        "Видубичі", "Славутич", "Осокорки", "Позняки", "Харківська",
        "Вирлиця", "Бориспільська", "Червоний хутір"
    ]
    
    for i in range(len(red_line) - 1):
        G.add_edge(red_line[i], red_line[i + 1], weight=TRAVEL_TIME, line="червона")
    
    for i in range(len(blue_line) - 1):
        G.add_edge(blue_line[i], blue_line[i + 1], weight=TRAVEL_TIME, line="синя")
    
    for i in range(len(green_line) - 1):
        G.add_edge(green_line[i], green_line[i + 1], weight=TRAVEL_TIME, line="зелена")
    
    G.add_edge("Хрещатик", "Майдан Незалежності", weight=TRANSFER_TIME, line="перехід")
    G.add_edge("Театральна", "Золоті ворота", weight=TRANSFER_TIME, line="перехід")
    G.add_edge("Площа Льва Толстого", "Палац спорту", weight=TRANSFER_TIME, line="перехід")
    
    return G


def dijkstra(graph, start):
    distances = {node: float('infinity') for node in graph.nodes()}
    distances[start] = 0
    
    previous = {node: None for node in graph.nodes()}
    
    priority_queue = [(0, start)]
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        if current_distance > distances[current_node]:
            continue
        
        for neighbor, attributes in graph[current_node].items():
            weight = attributes.get('weight', 1)
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))
                
    return distances, previous


def reconstruct_path(previous, start, end):
    path = []
    current_node = end
    
    while current_node is not None:
        path.append(current_node)
        if current_node == start:
            break
        current_node = previous[current_node]
    
    path.reverse()
    
    if path[0] == start:
        return path
    else:
        return []


def print_shortest_paths(distances, previous, start_node, target_nodes=None):
    print(f"Найкоротші шляхи від станції '{start_node}':\n")
    
    nodes_to_print = target_nodes if target_nodes else distances.keys()
    
    for destination in nodes_to_print:
        if destination == start_node:
            continue
            
        distance = distances[destination]
        path = reconstruct_path(previous, start_node, destination)
        
        if distance == float('infinity'):
            print(f"До станції '{destination}': Шлях не знайдено")
        else:
            print(f"До '{destination}': {distance} хв, шлях: {' -> '.join(path)}")


def main():
    G = create_weighted_kyiv_metro_graph()
    
    start_station = "Теремки"
    
    distances, previous = dijkstra(G, start_station)
    
    print_shortest_paths(distances, previous, start_station)

if __name__ == "__main__":
    main()
