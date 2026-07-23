# Smart Navigation Using Graph Theory

This mini-project demonstrates a city navigation system using Graph Theory, NetworkX, and Matplotlib.

## Overview
- Nodes represent regional transit and logistics hubs around Udupi, Manipal, Mangaluru, and nearby taluks.
- Weighted edges represent distances in kilometers between strategic transport nodes.
- The project performs comprehensive graph analysis including shortest paths, cycles, MST, connectivity, coloring, and directed/undirected route models.

## Files
- `smart_navigation_graph.py`: Main Python implementation.
- `requirements.txt`: Required Python packages.

## How to Run
1. Install dependencies in your virtual environment or system Python:
   ```powershell
   pip install -r requirements.txt
   ```
2. Run the project script:
   ```powershell
   python .\smart_navigation_graph.py
   ```
   If your system Python is `c:/python314/python.exe`, use:
   ```powershell
   c:/python314/python.exe .\smart_navigation_graph.py
   ```
3. View output files in the `outputs/` folder.

## Output Files
- `outputs/undirected_regional_network.png`
- `outputs/directed_regional_network.png`
- `outputs/minimum_spanning_tree.png`
- `outputs/node_coloring_map.png`
- `outputs/07.pdf` (team report)

## Analysis Covered
- Shortest path from `Kundapura Taluk` to `Mangaluru Central`
- All-pairs shortest paths
- Cycle detection
- Eulerian and Eulerian path checks
- Connected components
- Minimum spanning tree (MST)
- Articulation points and bridges
- Planarity check
- Graph coloring

## Notes
The graph models a regional transit network using Udupi_Service_Bus_Stand, Udupi_City_Bus_Stand, Manipal_Eshwar_Nagar, Karkala_Taluk, Kundapura_Taluk, Malpe_Port, Hejamadi_Toll, and Mangaluru_Central. The visualization uses explicit coordinates for neat spacing and clean presentation.
