from PIL import Image as PILImage
import os
import uuid
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
import logging

logger = logging.getLogger("smartdata")

def generate_dashboard_png(dashboard_json: dict, output_dir: str):
    """
    Generates a full dashboard snapshot by combining KPIs and real charts vertically.
    """
    try:
        dashboard_id = dashboard_json.get("dashboard_id", "snapshot")
        charts_dir = os.path.join(output_dir, "charts")
        filepath = os.path.join(output_dir, "snapshot.png")
        
        # 1. Gather all images (KPIs are harder to render purely as images without matplotlib here, 
        # but for v10 PNG export, we'll try to combine existing chart PNGs)
        chart_files = []
        if os.path.exists(charts_dir):
            chart_files = [os.path.join(charts_dir, f) for f in os.listdir(charts_dir) if f.endswith(".png")]
        
        if not chart_files:
            logger.warning("No charts found to generate PNG snapshot.")
            return None

        # Simple vertical stack for now to meet v10 requirements
        images = [PILImage.open(x) for x in chart_files]
        widths, heights = zip(*(i.size for i in images))

        max_width = max(widths)
        total_height = sum(heights)

        new_im = PILImage.new('RGB', (max_width, total_height), color='#020617')

        y_offset = 0
        for im in images:
            new_im.paste(im, (0, y_offset))
            y_offset += im.size[1]

        new_im.save(filepath)
        return filepath
    except Exception as e:
        logger.error(f"PNG Export Error: {str(e)}")
        return None

def generate_dashboard_pdf(dashboard_json: dict, output_dir: str):
    """
    Generates a professional PDF report with embedded real charts.
    """
    try:
        filepath = os.path.join(output_dir, "report.pdf")
        charts_dir = os.path.join(output_dir, "charts")
        
        doc = SimpleDocTemplate(filepath, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []
        
        # Title
        title_style = styles['Title']
        title_style.textColor = colors.HexColor("#3b82f6")
        elements.append(Paragraph(dashboard_json.get("dashboard_title", "Enterprise Intelligence Report"), title_style))
        elements.append(Spacer(1, 12))
        
        # Executive Summary
        elements.append(Paragraph("Executive Summary", styles['Heading2']))
        elements.append(Paragraph(dashboard_json.get("summary", "Automated analysis report."), styles['Normal']))
        elements.append(Spacer(1, 20))
        
        # KPI Section
        layout = dashboard_json.get("layout", [])
        kpis = [c for c in layout if c["type"] == "kpi"]
        if kpis:
            data = [["Metric", "Value"]]
            for k in kpis:
                data.append([k.get("title", "Metric"), str(k.get("value", "N/A"))])
            
            t = Table(data, colWidths=[350, 100])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1e293b")),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor("#f8fafc")),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
            ]))
            elements.append(t)
            elements.append(Spacer(1, 30))
            
        # Embedded Charts
        charts = [c for c in layout if "chart" in c["type"]]
        for chart in charts:
            elements.append(Paragraph(chart["title"], styles['Heading3']))
            elements.append(Paragraph(chart.get("description", ""), styles['Normal']))
            
            # Embed real image if it exists
            safe_name = chart["title"].lower().replace(" ", "_").replace("/", "_")
            chart_path = os.path.join(charts_dir, f"{safe_name}.png")
            
            if os.path.exists(chart_path):
                elements.append(Spacer(1, 10))
                elements.append(Image(chart_path, width=450, height=225))
                elements.append(Spacer(1, 15))
            else:
                elements.append(Paragraph("[Data Visualization Placeholder]", styles['Italic']))
                elements.append(Spacer(1, 15))
            
        doc.build(elements)
        return filepath
    except Exception as e:
        logger.error(f"PDF Export Error: {str(e)}")
        return None
