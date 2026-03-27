# Computational Geometry

A collection of computational geometry algorithms implemented in Python, created as part of university laboratory exercises. The project demonstrates fundamental algorithms for point classification, convex hull computation, polygon triangulation, and line segment intersection detection.

## Features

This repository contains implementations of several key computational geometry algorithms:

- **Point Classification** (LAB1): Determine whether points lie to the left, right, or are collinear with respect to a line segment
- **Convex Hull** (LAB2): Compute the convex hull of a point set using various algorithms
- **Polygon Triangulation** (LAB3): Triangulate y-monotone polygons and classify polygon vertices
- **Line Sweep Algorithm** (LAB4): Detect and compute all intersections between line segments using plane sweep technique

## Project Structure

```
Computational-geometry/
├── LAB1/           # Point classification algorithms
├── LAB2/           # Convex hull algorithms
├── LAB3/           # Polygon triangulation
├── LAB4/           # Line segment intersection
└── functions/      # Shared visualization utilities
    └── vis.py      # Plotting and animation functions
```

## Getting Started

### Prerequisites

- Python 3.12 or higher
- Jupyter Notebook

### Required Libraries

Install the required dependencies:

```bash
pip install numpy pandas matplotlib seaborn sortedcontainers
```

**Core dependencies:**
- `numpy` (≥1.26.4) - Numerical operations
- `pandas` (≥2.2.2) - Data processing
- `matplotlib` (≥3.8.0) - Plotting and visualization
- `seaborn` (≥0.13.2) - Enhanced data visualization
- `sortedcontainers` - Efficient sorted data structures

### Usage

Navigate to any lab directory and open the Jupyter notebooks to explore the implementations:

```bash
cd LAB1  # or LAB2, LAB3, LAB4
jupyter notebook
```

Each lab directory contains:
- Jupyter notebooks with algorithm implementations
- Test data and visualizations
- Detailed reports

## Visualization Features

The project includes custom visualization utilities in `functions/vis.py`:

### Point Classification Visualization
```python
from functions.vis import draw_plot

# Visualize point classification relative to a line segment
draw_plot(data, point_a, point_b)
```

Creates a plot showing:
- Points classified as left (blue), right (orange), or collinear (green)
- Marginal density distributions
- The reference line segment in red

### Algorithm Animation
```python
from functions.vis import animation_gif

# Create animated GIF of algorithm execution
animation_gif(algorithm_generator, points, 'output.gif', 'Algorithm Name')
```

Generates step-by-step animations showing:
- All input points (gray)
- Current edge being processed (red)
- Convex hull edges (blue)
- Hull vertices (dark blue)

## Algorithm Implementations

### LAB1: Point Classification
Implements multiple methods to classify points relative to a line segment:
- Matrix determinant method (3×3)
- Cross product method
- Orientation test with floating-point tolerance

### LAB2: Convex Hull
Includes implementations and analysis of convex hull algorithms with performance benchmarks on various point distributions.

### LAB3: Polygon Triangulation
Features algorithms for:
- Y-monotonicity checking
- Vertex classification (start, end, merge, split, regular)
- Triangulation of y-monotone polygons

### LAB4: Line Sweep
Implements the Bentley-Ottmann algorithm for detecting line segment intersections using:
- Event queue management
- Status structure with sorted active segments
- Efficient intersection detection

## Documentation

Each laboratory exercise includes comprehensive documentation:
- **Compiled PDFs** with results and analysis
- **Test data** and visualization outputs

The reports cover:
- Theoretical foundations of each algorithm
- Implementation details
- Performance analysis
- Test cases and edge cases
- Visual results and conclusions

## Technical Details

**Development Environment:**
- Python 3.12.7
- Jupyter Notebook
- Windows 11 Pro (Build 22631)
- AMD Ryzen 5 8645HS

## Lab Reports

Detailed reports for each lab are available in Polish:
- `LAB1/zborowska_1_spr.pdf` - Point classification analysis
- `LAB2/zborowska_2_spr.pdf` - Convex hull algorithms
- `LAB3/zborowska_3_spr.pdf` - Polygon triangulation
- `LAB4/zborowska_4_spr.pdf` - Line segment intersections

## Author

Patrycja Zborowska

## Academic Context

This project was created as part of the *Algorytmy Geometryczne* (Computational Geometry Algorithms) course, demonstrating fundamental concepts in computational geometry through practical implementations and visualizations.

## References

The implementations follow standard computational geometry algorithms as described in:
- Computational Geometry: Algorithms and Applications (de Berg et al.)
- Introduction to Algorithms (Cormen et al.)

This repository makes use of visualization and testing tools provided by the BIT Science Club: [aghbit/Algorytmy-Geometryczne](https://github.com/aghbit/Algorytmy-Geometryczne). These files are not included in this repository and must be obtained separately.
