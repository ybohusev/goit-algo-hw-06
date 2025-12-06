import networkx as nx
import matplotlib.pyplot as plt

def create_kyiv_metro_graph():
    G = nx.Graph()
    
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
        G.add_edge(red_line[i], red_line[i + 1], line="червона")
    
    for i in range(len(blue_line) - 1):
        G.add_edge(blue_line[i], blue_line[i + 1], line="синя")
    
    for i in range(len(green_line) - 1):
        G.add_edge(green_line[i], green_line[i + 1], line="зелена")
    
    G.add_edge("Хрещатик", "Майдан Незалежності", line="перехід")
    G.add_edge("Театральна", "Золоті ворота", line="перехід")
    G.add_edge("Площа Льва Толстого", "Палац спорту", line="перехід")
    
    return G

def dfs_path(graph, start, goal):
    stack = [(start, [start])]
    visited = set()
    
    while stack:
        (vertex, path) = stack.pop()
        
        if vertex not in visited:
            if vertex == goal:
                return path
            
            visited.add(vertex)
            
            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return None

def bfs_path(graph, start, goal):
    try:
        path = list(nx.shortest_path(graph, start, goal))
        return path
    except nx.NetworkXNoPath:
        return None

def compare_dfs_bfs(G, start_station, end_station):
    print(f"Пошук шляху від '{start_station}' до '{end_station}':\n")
    
    dfs_result = dfs_path(G, start_station, end_station)
    print(f"DFS шлях ({len(dfs_result) if dfs_result else 0} станцій):")
    print(" -> ".join(dfs_result) if dfs_result else "Шлях не знайдено")
    
    print("-" * 50)

    bfs_result = bfs_path(G, start_station, end_station)
    print(f"BFS шлях ({len(bfs_result) if bfs_result else 0} станцій):")
    print(" -> ".join(bfs_result) if bfs_result else "Шлях не знайдено")

def main():
    G = create_kyiv_metro_graph()
    
    start_station = "Героїв Дніпра"
    end_station = "Теремки"
    
    start_station_2 = "Академмістечко"
    end_station_2 = "Червоний хутір"
    
    print("ТЕСТ 1: Пряма лінія")
    compare_dfs_bfs(G, start_station, end_station)
    
    print("ТЕСТ 2: З пересадкою")
    compare_dfs_bfs(G, start_station_2, end_station_2)

if __name__ == "__main__":
    main()
