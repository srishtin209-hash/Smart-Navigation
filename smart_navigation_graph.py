import os
import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages


TEAM_NUMBER = "07"
TEAM_MEMBERS = ["Member 1", "Member 2", "Member 3"]


# ==========================================
# 1. GRAPH INITIALIZATION & GEOGRAPHIC LAYOUT
# ==========================================


def create_undirected_regional_graph():
    G_undir = nx.Graph()
    regional_edges = [
        ("Kundapura_Taluk", "Udupi_City_Bus_Stand", 36),
        ("Udupi_City_Bus_Stand", "Udupi_Service_Bus_Stand", 1),
        ("Udupi_Service_Bus_Stand", "Manipal_Eshwar_Nagar", 6),
        ("Udupi_Service_Bus_Stand", "Malpe_Port", 7),
        ("Manipal_Eshwar_Nagar", "Karkala_Taluk", 30),
        ("Kundapura_Taluk", "Karkala_Taluk", 50),
        ("Udupi_Service_Bus_Stand", "Hejamadi_Toll", 28),
        ("Malpe_Port", "Hejamadi_Toll", 30),
        ("Hejamadi_Toll", "Mangaluru_Central", 27),
    ]
    G_undir.add_weighted_edges_from(regional_edges)
    return G_undir


def create_directed_regional_graph():
    G_dir = nx.DiGraph()
    regional_edges = [
        ("Kundapura_Taluk", "Udupi_City_Bus_Stand", 36),
        ("Udupi_City_Bus_Stand", "Udupi_Service_Bus_Stand", 1),
        ("Udupi_Service_Bus_Stand", "Manipal_Eshwar_Nagar", 6),
        ("Udupi_Service_Bus_Stand", "Malpe_Port", 7),
        ("Manipal_Eshwar_Nagar", "Karkala_Taluk", 30),
        ("Kundapura_Taluk", "Karkala_Taluk", 50),
        ("Udupi_Service_Bus_Stand", "Hejamadi_Toll", 28),
        ("Malpe_Port", "Hejamadi_Toll", 30),
        ("Hejamadi_Toll", "Mangaluru_Central", 27),
    ]
    G_dir.add_weighted_edges_from(regional_edges)
    return G_dir


custom_pos = {
    "Kundapura_Taluk": (1.0, 9.0),
    "Udupi_City_Bus_Stand": (2.5, 7.0),
    "Udupi_Service_Bus_Stand": (4.0, 6.0),
    "Manipal_Eshwar_Nagar": (6.0, 6.5),
    "Karkala_Taluk": (8.0, 8.0),
    "Malpe_Port": (2.0, 2.0),
    "Hejamadi_Toll": (5.0, 1.0),
    "Mangaluru_Central": (8.0, 0.5),
}


def render_graph(graph_obj, title_str, file_path=None, node_color_arr="lightblue", edge_color_val="#4A4A4A"):
    plt.figure(figsize=(12, 8))
    node_labels = {
        "Kundapura_Taluk": "Kundapura\nTaluk",
        "Udupi_City_Bus_Stand": "Udupi\nCity\nBus Stand",
        "Udupi_Service_Bus_Stand": "Udupi\nService\nBus Stand",
        "Manipal_Eshwar_Nagar": "Manipal\nEshwar\nNagar",
        "Karkala_Taluk": "Karkala\nTaluk",
        "Malpe_Port": "Malpe\nPort",
        "Hejamadi_Toll": "Hejamadi\nToll",
        "Mangaluru_Central": "Mangaluru\nCentral",
    }
    nx.draw_networkx_nodes(
        graph_obj,
        custom_pos,
        node_color=node_color_arr,
        node_size=3500,
        edgecolors="black",
        linewidths=1.25,
    )
    nx.draw_networkx_labels(
        graph_obj,
        custom_pos,
        labels=node_labels,
        font_size=7,
        font_weight="bold",
        font_family="sans-serif",
    )

    if graph_obj.is_directed():
        nx.draw_networkx_edges(
            graph_obj,
            custom_pos,
            width=2.8,
            edge_color=edge_color_val,
            arrows=True,
            arrowstyle='-|>',
            arrowsize=20,
            min_source_margin=25,
            min_target_margin=25,
            connectionstyle='arc3,rad=0',
        )
    else:
        nx.draw_networkx_edges(
            graph_obj,
            custom_pos,
            width=2.5,
            edge_color=edge_color_val,
            arrows=False,
        )

    edge_labels = nx.get_edge_attributes(graph_obj, "weight")
    formatted_edge_labels = {k: f"{v} km" for k, v in edge_labels.items()}
    nx.draw_networkx_edge_labels(
        graph_obj,
        custom_pos,
        edge_labels=formatted_edge_labels,
        font_size=9,
        font_color="darkred",
        label_pos=0.5,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray"),
    )

    plt.title(title_str, fontsize=14, fontweight="bold", pad=18)
    plt.axis("off")
    plt.tight_layout()
    if file_path:
        plt.savefig(file_path, bbox_inches="tight")
    plt.close()


def analyze_undirected_graph(G):
    analysis = {}
    source_node = "Kundapura_Taluk"
    target_node = "Mangaluru_Central"
    analysis["type"] = "Undirected"
    analysis["shortest_path"] = nx.shortest_path(G, source=source_node, target=target_node, weight="weight")
    analysis["shortest_distance"] = nx.shortest_path_length(G, source=source_node, target=target_node, weight="weight")
    analysis["all_pairs_shortest_paths"] = dict(nx.all_pairs_dijkstra_path(G, weight="weight"))
    analysis["cycles"] = list(nx.cycle_basis(G))
    analysis["is_eulerian"] = nx.is_eulerian(G)
    analysis["has_eulerian_path"] = nx.has_eulerian_path(G)
    analysis["connected_components"] = list(nx.connected_components(G))
    analysis["mst"] = nx.minimum_spanning_tree(G)
    analysis["articulation_points"] = list(nx.articulation_points(G))
    analysis["bridges"] = list(nx.bridges(G))
    analysis["is_planar"] = nx.check_planarity(G)[0]
    analysis["coloring"] = nx.coloring.greedy_color(G, strategy="largest_first")
    analysis["source_node"] = source_node
    analysis["target_node"] = target_node
    return analysis


def analyze_directed_graph(G):
    analysis = {}
    source_node = "Kundapura_Taluk"
    target_node = "Mangaluru_Central"
    analysis["type"] = "Directed"
    analysis["shortest_path"] = nx.shortest_path(G, source=source_node, target=target_node, weight="weight")
    analysis["shortest_distance"] = nx.shortest_path_length(G, source=source_node, target=target_node, weight="weight")
    analysis["all_pairs_shortest_paths"] = dict(nx.all_pairs_dijkstra_path(G, weight="weight"))
    analysis["simple_cycles"] = list(nx.simple_cycles(G))
    analysis["is_eulerian"] = nx.is_eulerian(G)
    analysis["has_eulerian_path"] = nx.has_eulerian_path(G)
    analysis["strongly_connected"] = nx.is_strongly_connected(G)
    analysis["weakly_connected_components"] = list(nx.weakly_connected_components(G))
    analysis["is_planar"] = nx.check_planarity(G.to_undirected())[0]
    analysis["coloring"] = nx.coloring.greedy_color(G.to_undirected(), strategy="largest_first")
    analysis["source_node"] = source_node
    analysis["target_node"] = target_node
    return analysis


def formatted_node(name):
    return name.replace("_", " ")


def analysis_summary_lines(analysis):
    lines = []
    lines.append(f"Graph Type: {analysis['type']}")
    lines.append(f"Source: {formatted_node(analysis['source_node'])}")
    lines.append(f"Target: {formatted_node(analysis['target_node'])}")
    lines.append("")
    lines.append("Shortest Path:")
    lines.append("  " + " -> ".join(formatted_node(node) for node in analysis["shortest_path"]))
    lines.append(f"  Total Distance: {analysis['shortest_distance']} km")
    lines.append("")
    if analysis["type"] == "Undirected":
        lines.append(f"Number of Connected Components: {len(analysis['connected_components'])}")
        lines.append(f"Is Eulerian Circuit: {analysis['is_eulerian']}")
        lines.append(f"Has Eulerian Path: {analysis['has_eulerian_path']}")
        lines.append(f"Articulation Points: {', '.join(formatted_node(n) for n in analysis['articulation_points']) or 'None'}")
        lines.append(f"Bridges: {', '.join(f'{formatted_node(u)}-{formatted_node(v)}' for u, v in analysis['bridges']) or 'None'}")
        lines.append(f"Planar: {analysis['is_planar']}")
        lines.append(f"Color Count: {max(analysis['coloring'].values()) + 1}")
        lines.append(f"Cycle Basis Count: {len(analysis['cycles'])}")
    else:
        lines.append(f"Strongly Connected: {analysis['strongly_connected']}")
        lines.append(f"Weakly Connected Components: {len(analysis['weakly_connected_components'])}")
        lines.append(f"Is Eulerian Circuit: {analysis['is_eulerian']}")
        lines.append(f"Has Eulerian Path: {analysis['has_eulerian_path']}")
        lines.append(f"Planar (undirected view): {analysis['is_planar']}")
        lines.append(f"Color Count: {max(analysis['coloring'].values()) + 1}")
        lines.append(f"Directed Simple Cycles: {len(analysis['simple_cycles'])}")
    return lines


def save_text_page(pdf, title, lines):
    fig = plt.figure(figsize=(8.5, 11))
    fig.suptitle(title, fontsize=20, fontweight='bold', y=0.95)
    text = "\n".join(lines)
    fig.text(0.05, 0.92, text, fontsize=11, va='top', family='monospace')
    plt.axis('off')
    pdf.savefig(fig, bbox_inches='tight')
    plt.close()



def print_analysis(analysis):
    print(f"\n=== {analysis['type'].upper()} GRAPH ANALYSIS ===\n")
    source_node = formatted_node(analysis.get("source_node", "Source"))
    target_node = formatted_node(analysis.get("target_node", "Target"))
    shortest_path = [formatted_node(node) for node in analysis["shortest_path"]]
    print(f"Shortest Path from {source_node} to {target_node}:")
    print("   Route:", " -> ".join(shortest_path))
    print("   Total Distance:", analysis["shortest_distance"], "km")

    print("\nTop shortest path examples:")
    for source, paths in list(analysis["all_pairs_shortest_paths"].items())[:3]:
        formatted_path = [formatted_node(node) for node in paths]
        print(f"   From {formatted_node(source)}: {formatted_path}")

    if analysis["type"] == "Undirected":
        print("\nCycles Detected:", [[formatted_node(node) for node in cycle] for cycle in analysis["cycles"]])
        print("Eulerian Circuit Present:", analysis["is_eulerian"])
        print("Eulerian Path Present:", analysis["has_eulerian_path"])
        print("Connected Components:", [sorted([formatted_node(node) for node in comp]) for comp in analysis["connected_components"]])
        print("Articulation Points:", [formatted_node(node) for node in analysis["articulation_points"]])
        print("Bridges:", [(formatted_node(u), formatted_node(v)) for u, v in analysis["bridges"]])
        print("Planar Graph:", analysis["is_planar"])
    else:
        print("\nDirected Simple Cycles:", [[formatted_node(node) for node in cycle] for cycle in analysis["simple_cycles"]])
        print("Strongly Connected:", analysis["strongly_connected"])
        print("Weakly Connected Components:", [sorted([formatted_node(node) for node in comp]) for comp in analysis["weakly_connected_components"]])
        print("Eulerian Circuit Present:", analysis["is_eulerian"])
        print("Eulerian Path Present:", analysis["has_eulerian_path"])
        print("Planar Graph (undirected view):", analysis["is_planar"])

    print("Graph Coloring:")
    print("   Colors used:", max(analysis["coloring"].values()) + 1)
    for node, color in analysis["coloring"].items():
        print(f"   {formatted_node(node):30} -> Color {color}")


def main():
    output_dir = os.path.join(os.path.dirname(__file__), "outputs")
    os.makedirs(output_dir, exist_ok=True)

    G = create_undirected_regional_graph()
    DG = create_directed_regional_graph()

    render_graph(
        G,
        "Undirected Graph",
        file_path=os.path.join(output_dir, "undirected_regional_network.png"),
    )
    render_graph(
        DG,
        "Directed Graph",
        file_path=os.path.join(output_dir, "directed_regional_network.png"),
        node_color_arr="lightcoral",
        edge_color_val="brown",
    )
    render_graph(
        G,
        "Graph Used for Analysis",
        file_path=os.path.join(output_dir, "analysis_graph.png"),
    )

    analysis_undir = analyze_undirected_graph(G)
    analysis_dir = analyze_directed_graph(DG)

    print_analysis(analysis_undir)
    print_analysis(analysis_dir)

    mst_subgraph = analysis_undir["mst"]
    mst_total_cost = sum(attr["weight"] for _, _, attr in mst_subgraph.edges(data=True))
    print(f"\nMST Total Distance: {mst_total_cost} km")
    render_graph(
        mst_subgraph,
        "Minimum Spanning Tree",
        file_path=os.path.join(output_dir, "minimum_spanning_tree.png"),
        node_color_arr="lightgreen",
        edge_color_val="green",
    )

    render_graph(
        G,
        "Node Coloring",
        file_path=os.path.join(output_dir, "node_coloring_map.png"),
        node_color_arr=[analysis_undir["coloring"][node] for node in G.nodes()],
    )

    report_path = create_project_report(analysis_undir, analysis_dir, output_dir)

    print("\nDirected graph edges (same regional map, directed):")
    for u, v, w in DG.edges(data="weight"):
        print(f"  {formatted_node(u)} -> {formatted_node(v)}, {w} km")
    print("   Strongly connected:", analysis_dir["strongly_connected"])
    print(f"\nGenerated report: {report_path}")
    print("Project complete. Visualizations and PDF report saved to the 'outputs' folder.")


if __name__ == "__main__":
    main()
