import seaborn as sns
from matplotlib import pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

def draw_plot(data, a, b):
    '''
    Rysuje punkty z DataFrame oraz odcinek między punktami a i b za pomocą seaborn.
    Argumenty:
        data (pd.DataFrame): DataFrame z kolumnami 'X', 'Y', 'category'
        a, b (tuple): punkty końcowe odcinka
    Legenda:
        L - lewo, R - prawo, ON - współliniowo
    '''
    legend_colors = {'L': '#1f77b4', 'R': '#ff7f0e', 'ON': '#2ca02c'}

    # Utwórz jointplot
    g = sns.jointplot(data=data, x='X', y='Y', kind="scatter", 
                     marginal_kws={'element': 'step', 'fill': False})
    
    # Wyczyść osie
    g.ax_joint.clear()
    g.ax_marg_x.clear()
    g.ax_marg_y.clear()
    
    # Dodaj punkty i krzywe gęstości dla każdej kategorii
    for cat, color in legend_colors.items():
        subset = data[data['category'] == cat]
        if not subset.empty:
            # Punkty na głównym wykresie
            g.ax_joint.scatter(subset['X'], subset['Y'], color=color, s=20, 
                             alpha=0.3, edgecolors='white', linewidths=0.2)
            # Krzywe gęstości na marginesach
            sns.kdeplot(data=subset, x='X', ax=g.ax_marg_x, color=color, 
                       fill=True, alpha=0.3, legend=False)
            sns.kdeplot(data=subset, y='Y', ax=g.ax_marg_y, color=color, 
                       fill=True, alpha=0.3, legend=False)
    
    # Rysuj odcinek ab
    g.ax_joint.plot([a[0], b[0]], [a[1], b[1]], color='red', linewidth=1)
    
    # Formatowanie
    for ax in [g.ax_marg_x, g.ax_marg_y]:
        ax.set_xlabel('')
        ax.set_ylabel('')
    
    g.ax_joint.grid(True, alpha=0.3)
    g.ax_joint.set_xlabel('X')
    g.ax_joint.set_ylabel('Y')


def animation_gif(algorithm_generator, points, filename, algorithm_name, interval=500):
    """
    Tworzy animację algorytmu i zapisuje do pliku GIF.
    Kolory:
    - szary: wszystkie punkty wejściowe
    - czerwony: aktualnie rozpatrywana krawędź
    - niebieski: boki otoczki
    - ciemnoniebieski: wierzchołki otoczki (wyróżnione)
    """
    states = list(algorithm_generator(points))
    fig, ax = plt.subplots(figsize=(8, 8))

    all_x = [p[0] for p in points]
    all_y = [p[1] for p in points]
    xmin, xmax = min(all_x), max(all_x)
    ymin, ymax = min(all_y), max(all_y)
    margin_x = (xmax - xmin) * 0.1 if xmax > xmin else 1.0
    margin_y = (ymax - ymin) * 0.1 if ymax > ymin else 1.0

    # Ustawienia osi i siatki tylko raz
    ax.set_xlim(xmin - margin_x, xmax + margin_x)
    ax.set_ylim(ymin - margin_y, ymax + margin_y)
    ax.set_aspect('equal')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.grid(True, alpha=0.3)

    # Stałe artists: wszystkie punkty, obrys (linia), wierzchołki otoczki, rozpatrywana krawędź
    all_scatter = ax.scatter(all_x, all_y, c='gray', s=50, zorder=1)
    hull_line, = ax.plot([], [], 'b-', linewidth=2, zorder=3)
    hull_pts = ax.scatter([], [], c='blue', s=120, zorder=4, marker='o',
                          edgecolors='darkblue', linewidths=2)
    edge_line, = ax.plot([], [], 'r-', linewidth=3, zorder=5)

    # Legendę tworzymy raz (używamy obecnych artists)
    ax.legend([all_scatter, edge_line, hull_line, hull_pts],
              ['Wszystkie punkty', 'Rozpatrywana krawędź', 'Otoczka', 'Wierzchołki otoczki'],
              loc='upper right', fontsize=10)

    title = ax.set_title("", fontsize=14, fontweight='bold')

    def update(i):
        state = states[i]

        # Aktualizuj rozpatrywaną krawędź
        edge = state.get('current_edge')
        if edge:
            xdata = [edge[0][0], edge[1][0]]
            ydata = [edge[0][1], edge[1][1]]
            edge_line.set_data(xdata, ydata)
            edge_line.set_visible(True)
        else:
            edge_line.set_visible(False)

        # Aktualizuj otoczkę (linia + punkty)
        hull = state.get('hull') or []
        if len(hull) > 1:
            hx = [p[0] for p in hull] + [hull[0][0]]
            hy = [p[1] for p in hull] + [hull[0][1]]
            hull_line.set_data(hx, hy)
            hull_pts.set_offsets([(p[0], p[1]) for p in hull])
            hull_line.set_visible(True)
            hull_pts.set_visible(True)
        elif len(hull) == 1:
            # pojedynczy punkt otoczki
            hull_line.set_data([], [])
            hull_pts.set_offsets([(hull[0][0], hull[0][1])])
            hull_line.set_visible(False)
            hull_pts.set_visible(True)
        else:
            hull_line.set_data([], [])
            hull_pts.set_offsets([])
            hull_line.set_visible(False)
            hull_pts.set_visible(False)

        title.set_text(f"{algorithm_name} - Krok {i + 1}/{len(states)}")
        return edge_line, hull_line, hull_pts, title

    fps = max(1, 1000 // interval)
    anim = FuncAnimation(fig, update, frames=len(states), interval=interval, repeat=True)
    writer = PillowWriter(fps=fps)
    anim.save(filename, writer=writer)
    plt.close()