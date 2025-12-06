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
        "Площа Льва Толстого", "Олімпійська", "Палац Україна",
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


def visualize_graph(G):
    plt.figure(figsize=(16, 12))
    pos = nx.circular_layout(G)
    
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=500)
    
    edges_red = [(u, v) for u, v, d in G.edges(data=True) if d.get('line') == 'червона']
    edges_blue = [(u, v) for u, v, d in G.edges(data=True) if d.get('line') == 'синя']
    edges_green = [(u, v) for u, v, d in G.edges(data=True) if d.get('line') == 'зелена']
    edges_transfer = [(u, v) for u, v, d in G.edges(data=True) if d.get('line') == 'перехід']
    
    nx.draw_networkx_edges(G, pos, edges_red, edge_color='red')
    nx.draw_networkx_edges(G, pos, edges_blue, edge_color='blue')
    nx.draw_networkx_edges(G, pos, edges_green, edge_color='green')
    nx.draw_networkx_edges(G, pos, edges_transfer, edge_color='gray', style='dashed')
    
    nx.draw_networkx_labels(G, pos, font_size=8)
    
    plt.title("метро Києва", fontsize=16)
    plt.axis('off')
    plt.show()


def analyze_graph(G):
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    
    print(f"Кількість вершин (станцій): {num_nodes}")
    print(f"Кількість ребер (з'єднань): {num_edges}")
    
    degrees = dict(G.degree())
    
    print(f"Мінімальний ступінь: {min(degrees.values())}")
    print(f"Максимальний ступінь: {max(degrees.values())}")
    
    max_degree = max(degrees.values())
    hub_stations = [node for node, degree in degrees.items() if degree == max_degree]
    
    print(f"вузли з максимальним ступенем {max_degree}")
    for station in hub_stations:
        print(f"- {station}")


def main():
    G = create_kyiv_metro_graph()
    
    analyze_graph(G)
    
    visualize_graph(G)


if __name__ == "__main__":
    main()
