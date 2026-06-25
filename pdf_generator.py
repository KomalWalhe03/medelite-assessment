import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_facility_pdf(report_data, output_filename="outputs/facility_snapshot.pdf"):
    """
    Compiles the data map into a single table report matching the provided template structure.
    """
    os.makedirs(os.path.dirname(output_filename), exist_ok=True)
    
    # 0.5-inch margins for layout consistency
    doc = SimpleDocTemplate(
        output_filename, 
        pagesize=letter,
        rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'MainHeader',
        parent=styles['Heading1'],
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#003366"),
        alignment=1,
        spaceAfter=2
    )
    
    subtitle_style = ParagraphStyle(
        'SubHeader',
        parent=styles['Normal'],
        fontSize=12,
        leading=14,
        textColor=colors.HexColor("#555555"),
        alignment=1,
        spaceAfter=15
    )
    
    cell_text = styles['Normal']
    cell_bold = ParagraphStyle('CellBold', parent=styles['Normal'], fontName='Helvetica-Bold')
    
    # Standard header banner exactly as specified in the rules
    story.append(Paragraph("INFINITE - Managed by MEDELITE", title_style))
    story.append(Paragraph(f"FACILITY ASSESSMENT SNAPSHOT — {str(report_data['state']).upper()}", subtitle_style))
    
    # Unified table content mapping exactly to the sample files
    snapshot_table_data = [
        [Paragraph("Name of Facility", cell_bold), Paragraph(str(report_data["facility_name"]), cell_text)],
        [Paragraph("Location", cell_bold), Paragraph(str(report_data["location"]), cell_text)],
        [Paragraph("EMR", cell_bold), Paragraph(str(report_data["emr"]), cell_text)],
        [Paragraph("Census Capacity", cell_bold), Paragraph(f"{report_data['certified_beds']} Certified Beds", cell_text)],
        [Paragraph("Current Census", cell_bold), Paragraph(f"{report_data['current_census']} Residents per Day", cell_text)],
        [Paragraph("Type of Patient", cell_bold), Paragraph(str(report_data["patient_type"]), cell_text)],
        [Paragraph("Previous Coverage from Medelite", cell_bold), Paragraph(str(report_data["previous_coverage"]), cell_text)],
        [Paragraph("Previous Provider Performance from Medelite", cell_bold), Paragraph(str(report_data["provider_performance"]), cell_text)],
        [Paragraph("Medical Coverage", cell_bold), Paragraph(str(report_data["medical_coverage"]), cell_text)],
        [Paragraph("Overall Star Rating", cell_bold), Paragraph(f"{report_data['overall_rating']}", cell_text)],
        [Paragraph("Health Inspection", cell_bold), Paragraph(f"{report_data['health_inspection_rating']}", cell_text)],
        [Paragraph("Staffing", cell_bold), Paragraph(f"{report_data['staffing_rating']}", cell_text)],
        [Paragraph("Quality of Resident Care", cell_bold), Paragraph(f"{report_data['quality_rating']}", cell_text)],
        [Paragraph("Short Term Hospitalization", cell_bold), Paragraph(str(report_data["short_term_hospitalization"]), cell_text)],
        [Paragraph("STR State Avg. for Hospitalization", cell_bold), Paragraph(str(report_data["str_national_avg_hospitalization"]), cell_text)],
        [Paragraph("STR State National Avg. for Hospitalization", cell_bold), Paragraph(str(report_data["str_state_avg_hospitalization"]), cell_text)],
        [Paragraph("STR ED Visit", cell_bold), Paragraph(str(report_data["short_term_ed_visit"]), cell_text)],
        [Paragraph("STR ED Visits National Avg.", cell_bold), Paragraph(str(report_data["str_national_avg_ed"]), cell_text)],
        [Paragraph("STR ED Visits State Avg.", cell_bold), Paragraph(str(report_data["str_state_avg_ed"]), cell_text)],
        [Paragraph("LT Hospitalization", cell_bold), Paragraph(str(report_data["long_term_hospitalization"]), cell_text)],
        [Paragraph("LT National Avg. for Hospitalization", cell_bold), Paragraph(str(report_data["lt_national_avg_hospitalization"]), cell_text)],
        [Paragraph("LT State Avg. for Hospitalization", cell_bold), Paragraph(str(report_data["lt_state_avg_hospitalization"]), cell_text)],
        [Paragraph("ED Visit", cell_bold), Paragraph(str(report_data["long_term_ed_visit"]), cell_text)],
        [Paragraph("LT ED Visits National Avg.", cell_bold), Paragraph(str(report_data["lt_national_avg_ed"]), cell_text)],
        [Paragraph("LT ED Visits State Avg.", cell_bold), Paragraph(str(report_data["lt_state_avg_ed"]), cell_text)]
    ]
    
    # Set standard tabular dimensions
    report_table = Table(snapshot_table_data, colWidths=[240, 300])
    report_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CCCCCC")),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor("#F9FBFD")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(report_table)
    
    # Required profile reference link
    story.append(Spacer(1, 15))
    medicare_url = f"https://www.medicare.gov/care-compare/details/nursing-home/{report_data['ccn']}"
    link_style = ParagraphStyle('LinkStyle', parent=styles['Normal'], textColor=colors.HexColor("#003366"), alignment=1)
    story.append(Paragraph(f'Reference Profile: <a href="{medicare_url}"><u>Click Here for Medicare Care Compare Profile</u></a>', link_style))
    
    doc.build(story)
    return output_filename