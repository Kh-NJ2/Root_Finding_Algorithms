import pandas as pd
import math
import matplotlib.pyplot as plt


def bisection(f, a, b, E=0.01):
    if f(a) * f(b) >= 0:
        raise ValueError("Cannot be solved using bisection")
    
    N = math.ceil(math.log2((b - a) / E)) 
    
    table = []

    for i in range(N):
        c = (a + b) / 2
        table.append([i+1, round(a, 3), round(b, 3), round(c, 3), round(f(a), 3), round(f(b), 3), round(f(c), 3), abs(f(c)) < E, i+1 == N])
        
        if abs(f(c)) < E or i+1 == N:
            return pd.DataFrame(table, columns=['i', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', '|f(c)| < E', 'i = N']), round(c, 3)
        
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    
    return pd.DataFrame(table, columns=['i', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', '|f(c)| < E', 'i = N']), None


def secant(f, a, b, E=0.01):
    N = math.ceil(math.log2((b - a) / E))
    table = []
    for i in range(N):
        if abs(f(b)) < E or i == N:
            return pd.DataFrame(table, columns=['i', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', '|f(c)| < E', 'i = N']), round(b, 3)
        
        c = b - (f(b) * (b - a)) / (f(b) - f(a))
        table.append([i+1, round(a, 3), round(b, 3), round(c, 3), round(f(a), 3), round(f(b), 3), round(f(c), 3), abs(f(c)) < E, i+1 == N])
        a, b = b, c
    
    return pd.DataFrame(table, columns=['i', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', '|f(c)| < E', 'i = N']), None


def modified_secant(f, a, b, E=0.01):
    if f(a) * f(b) >= 0:
        raise ValueError("Cannot be solved using modified secant")
    
    N = math.ceil(math.log2((b - a) / E)) 

    table = []

    for i in range(N):
        c = b - f(b) * ((b - a) / (f(b) - f(a)))
        table.append([i+1, round(a, 3), round(b, 3), round(c, 3), round(f(a), 3), round(f(b), 3), round(f(c), 3), abs(f(c)) < E, i+1 == N])
        
        if abs(f(c)) < E or i+1 == N:
            return pd.DataFrame(table, columns=['i', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', '|f(c)| < E', 'i = N']), round(c, 3)
        
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    
    return pd.DataFrame(table, columns=['i', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', '|f(c)| < E', 'i = N']), None


def newton_raphson(f, df, x, N, E=0.01):
    table = []
    for i in range(N):
        f_x = f(x)
        df_x = df(x)
        if df_x == 0:
            return pd.DataFrame(table, columns=['i', 'x', 'f(x)', "f'(x)", '|f(x)| < E', 'i = N']), None
        
        X = x - f_x / df_x
        table.append([i+1, round(x, 3), round(f_x, 3), round(df_x, 3), abs(f_x) < E, i+1 == N])
        
        if abs(f_x) < E:
            return pd.DataFrame(table, columns=['i', 'x', 'f(x)', "f'(x)", '|f(x)| < E', 'i = N']), round(X, 3)
        
        x = X
    
    return pd.DataFrame(table, columns=['i', 'x', 'f(x)', "f'(x)", '|f(x)| < E', 'i = N']), None



def fixed_point(f, g, a, N, E=0.01):

    table = []
    for i in range(N):
        b = g(a)
        table.append([i+1, round(a, 3), round(f(a), 3), round(g(a), 3), abs(f(a)) < E, i+1 == N])
        
        if abs(f(a)) < E:
            return pd.DataFrame(table, columns=['i', 'x', 'f(x)', 'g(x)', '|f(x)| < E', 'i = N']), round(b, 3)
        
        a = b
    
    return pd.DataFrame(table, columns=['i', 'x', 'f(x)', 'g(x)', '|f(x)| < E', 'i = N']), round(b, 3)




def display_tables(titles, solutions, dfs):
    num_tables = len(dfs)
    screen, axes = plt.subplots(nrows=num_tables, ncols=1, figsize=(6, num_tables * 2), facecolor="lightpink")

    if num_tables == 1:
        axes = [axes]

    plt.subplots_adjust(hspace=0.3, wspace=1.3)  

    for ax, df, title, solution in zip(axes, dfs, titles, solutions):
        ax.axis("off") 

        ax.text(0.5, 1.05, title, fontsize=12, fontweight="bold", ha="center", color="black", transform=ax.transAxes)

        table = ax.table(
            cellText=df.values, 
            colLabels=df.columns, 
            cellLoc="center", 
            loc="center", 
            cellColours=[["white"] * df.shape[1]] * df.shape[0],  
            colColours=["lightgray"] * df.shape[1]
        )

        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.auto_set_column_width(col=list(range(len(df.columns))))

        for key, cell in table.get_celld().items():
            cell.set_edgecolor("black")
            cell.set_linewidth(1)

        ax.text(0.5, -0.15, f"Root: {solution if solution is not None else 'No root found'}", 
                fontsize=10, ha="center", fontweight="bold", color="red", transform=ax.transAxes)

    plt.tight_layout()
    plt.show()



def main():
    f = lambda x: x**2 - 3
    df = lambda x: 2*x
    g = lambda x: (3 + x**2) / (2*x)
    
    methods = [
        ("Bisection Method", bisection(f, 1, 2)),
        ("Secant Method", secant(f, 1, 2)),
        ("Modified Secant Method", modified_secant(f, 1, 2)),
        ("Newton-Raphson Method", newton_raphson(f, df, 1, 5)),
        ("Fixed Point Method", fixed_point(f, g, 1, 6))
    ]
    
    titles, solutions, tables = zip(*[(title, sol, table) for title, (table, sol) in methods])
    display_tables(titles, solutions, tables)

if __name__ == "__main__":
    main()
