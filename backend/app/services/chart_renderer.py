import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os
import logging

logger = logging.getLogger("smartdata")

# Setup styling for consistency with dark theme
def setup_style():
    plt.style.use('dark_background')
    plt.rcParams['figure.facecolor'] = '#020617'
    plt.rcParams['axes.facecolor'] = '#020617'
    plt.rcParams['grid.color'] = '#1e293b'
    plt.rcParams['axes.edgecolor'] = '#1e293b'
    plt.rcParams['axes.labelcolor'] = '#94a3b8'
    plt.rcParams['xtick.color'] = '#94a3b8'
    plt.rcParams['ytick.color'] = '#94a3b8'

def render_charts(dashboard_json: dict, output_dir: str):
    """
    Renders charts from dashboard JSON and saves to output_dir/charts/.
    """
    setup_style()
    charts_dir = os.path.join(output_dir, "charts")
    os.makedirs(charts_dir, exist_ok=True)
    
    chart_paths = {}
    layout = dashboard_json.get("layout", [])
    
    for component in layout:
        if "chart" not in component.get("type", ""):
            continue
            
        try:
            data = component.get("data", [])
            if not data:
                continue
                
            df = pd.DataFrame(data)
            plt.figure(figsize=(10, 5))
            
            chart_type = component.get("chart_type", "").lower()
            title = component.get("title", "Chart")
            
            # Identify columns
            cols = df.columns.tolist()
            if len(cols) < 2:
                logger.warning(f"Not enough columns for chart: {title}")
                continue
                
            x_col = cols[0]
            y_col = cols[1]

            if "age over time" in title.lower() or chart_type == "line":
                sns.lineplot(data=df, x=x_col, y=y_col, marker='o', color='#3b82f6', linewidth=2.5)
            elif "gender" in title.lower() or "count by gender" in title.lower():
                sns.barplot(data=df, x=x_col, y=y_col, palette="Blues_d")
            elif "count by age" in title.lower():
                 sns.barplot(data=df, x=x_col, y=y_col, palette="Blues_d")
            elif "average age" in title.lower() or "histogram" in chart_type:
                # If it's a histogram of the raw values (if only 1 col effectively)
                sns.histplot(df[y_col], kde=True, color='#3b82f6')
            else:
                # Fallback bar chart
                sns.barplot(data=df, x=x_col, y=y_col, palette="Blues_d")

            plt.title(title, fontsize=14, fontweight='bold', color='white', pad=20)
            plt.xticks(rotation=45)
            plt.grid(True, linestyle='--', alpha=0.3)
            plt.tight_layout()
            
            # Create a safe filename
            safe_name = title.lower().replace(" ", "_").replace("/", "_")
            file_path = os.path.join(charts_dir, f"{safe_name}.png")
            plt.savefig(file_path, dpi=120, bbox_inches='tight', transparent=True)
            plt.close()
            
            chart_paths[component.get("id", safe_name)] = file_path
            
        except Exception as e:
            logger.error(f"Failed to render chart {component.get('title')}: {str(e)}")
            if plt.get_fignums():
                plt.close()

    return chart_paths
