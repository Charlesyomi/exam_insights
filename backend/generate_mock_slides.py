"""
Generate mock lecture slides PDF for testing
Simulates a Reservoir Engineering course
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import os

def generate_mock_slides(output_path="test_data/reservoir_engineering_slides.pdf"):
    """Generate realistic lecture slides PDF"""
    
    # Create test_data directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Create PDF
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='darkblue',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=18,
        textColor='darkred',
        spaceAfter=20,
        spaceBefore=20
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=14,
        textColor='darkgreen',
        spaceAfter=15
    )
    
    # Course content structure
    course_content = [
        {
            "title": "PETROLEUM ENGINEERING 301",
            "subtitle": "Reservoir Engineering Fundamentals",
            "topics": []
        },
        {
            "title": "Chapter 1: Darcy's Law",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Darcy's Law",
                    "points": [
                        "Foundation of fluid flow in porous media",
                        "Linear relationship between flow rate and pressure gradient",
                        "Q = -kA(dP/dx)/μ",
                        "Applications in reservoir characterization"
                    ]
                },
                {
                    "heading": "Key Parameters",
                    "points": [
                        "Permeability (k) - measure of rock's ability to transmit fluids",
                        "Viscosity (μ) - fluid resistance to flow",
                        "Pressure gradient (dP/dx)",
                        "Cross-sectional area (A)"
                    ]
                }
            ]
        },
        {
            "title": "Chapter 2: Relative Permeability",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Relative Permeability Concepts",
                    "points": [
                        "Multiphase flow in porous media",
                        "Effective permeability vs absolute permeability",
                        "Saturation-dependent properties",
                        "Hysteresis effects"
                    ]
                },
                {
                    "heading": "Relative Permeability Curves",
                    "points": [
                        "Oil-water systems",
                        "Gas-oil systems",
                        "Three-phase flow considerations",
                        "Laboratory measurement techniques"
                    ]
                }
            ]
        },
        {
            "title": "Chapter 3: Material Balance Equations",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Material Balance Principle",
                    "points": [
                        "Conservation of mass in reservoir systems",
                        "Volume balance approach",
                        "Pressure-volume-temperature (PVT) relationships",
                        "Drive mechanisms identification"
                    ]
                },
                {
                    "heading": "Material Balance Applications",
                    "points": [
                        "Original oil in place (OOIP) estimation",
                        "Reservoir performance prediction",
                        "Water influx calculation",
                        "Gas cap expansion analysis"
                    ]
                }
            ]
        },
        {
            "title": "Chapter 4: Well Testing Analysis",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Well Testing Fundamentals",
                    "points": [
                        "Pressure transient analysis",
                        "Drawdown tests",
                        "Buildup tests",
                        "Interference tests"
                    ]
                },
                {
                    "heading": "Well Testing Interpretation",
                    "points": [
                        "Semi-log analysis",
                        "Type curve matching",
                        "Wellbore storage effects",
                        "Skin factor determination"
                    ]
                }
            ]
        },
        {
            "title": "Chapter 5: Reservoir Simulation",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Reservoir Simulation Overview",
                    "points": [
                        "Numerical methods for reservoir modeling",
                        "Finite difference approximations",
                        "Grid systems and discretization",
                        "Timestep selection"
                    ]
                },
                {
                    "heading": "Simulation Workflow",
                    "points": [
                        "Data gathering and quality control",
                        "Model initialization",
                        "History matching",
                        "Production forecasting"
                    ]
                }
            ]
        },
        {
            "title": "Chapter 6: Enhanced Oil Recovery",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Enhanced Oil Recovery Methods",
                    "points": [
                        "Waterflooding techniques",
                        "Gas injection (CO2, N2, hydrocarbon)",
                        "Chemical flooding (polymer, surfactant)",
                        "Thermal recovery (steam, in-situ combustion)"
                    ]
                },
                {
                    "heading": "EOR Screening Criteria",
                    "points": [
                        "Reservoir properties assessment",
                        "Fluid properties evaluation",
                        "Economic feasibility analysis",
                        "Environmental considerations"
                    ]
                }
            ]
        },
        {
            "title": "Chapter 7: Capillary Pressure",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Capillary Pressure Theory",
                    "points": [
                        "Interfacial tension effects",
                        "Wettability and contact angle",
                        "Young-Laplace equation",
                        "Leverett J-function"
                    ]
                },
                {
                    "heading": "Capillary Pressure Applications",
                    "points": [
                        "Fluid distribution in reservoirs",
                        "Free water level determination",
                        "Transition zone characterization",
                        "Pore size distribution analysis"
                    ]
                }
            ]
        },
        {
            "title": "Chapter 8: Diffusivity Equation",
            "subtitle": None,
            "topics": [
                {
                    "heading": "Diffusivity Equation Derivation",
                    "points": [
                        "Continuity equation",
                        "Darcy's law substitution",
                        "Equation of state",
                        "Rock and fluid compressibility"
                    ]
                },
                {
                    "heading": "Diffusivity Solutions",
                    "points": [
                        "Radial flow solutions",
                        "Linear flow solutions",
                        "Boundary conditions",
                        "Dimensionless variables"
                    ]
                }
            ]
        }
    ]
    
    # Generate slides
    for section in course_content:
        # Title slide
        story.append(Spacer(1, 1.5*inch))
        story.append(Paragraph(section["title"], title_style))
        
        if section["subtitle"]:
            story.append(Spacer(1, 0.3*inch))
            story.append(Paragraph(section["subtitle"], heading_style))
        
        story.append(PageBreak())
        
        # Topic slides
        for topic in section["topics"]:
            story.append(Paragraph(topic["heading"], heading_style))
            story.append(Spacer(1, 0.2*inch))
            
            for point in topic["points"]:
                story.append(Paragraph(f"• {point}", styles['Normal']))
                story.append(Spacer(1, 0.1*inch))
            
            story.append(PageBreak())
    
    # Build PDF
    doc.build(story)
    print(f"✅ Mock lecture slides created: {output_path}")
    print(f"   Total pages: ~{len(course_content) * 3}")
    print(f"   Topics covered: 8 main topics")

if __name__ == "__main__":
    generate_mock_slides()