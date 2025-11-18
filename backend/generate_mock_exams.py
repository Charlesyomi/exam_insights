"""
Generate mock exam papers for 5 years (2020-2024)
Realistic questions with varying difficulty and types
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER
import os
import random

def generate_mock_exams():
    """Generate 5 years of mock exam papers"""
    
    # Create test_data directory
    os.makedirs("test_data", exist_ok=True)
    
    # Question bank organized by topic
    question_bank = {
        "Darcy's Law": [
            ("Derive Darcy's Law from first principles and explain its limitations in high-velocity flow regimes.", "derivation", 20),
            ("Calculate the flow rate through a core sample given: k=100mD, A=10cm², μ=2cp, ΔP=50psi, L=5cm.", "numerical", 15),
            ("Explain how Darcy's Law applies to radial flow in petroleum reservoirs.", "essay", 15),
            ("Which of the following is NOT an assumption of Darcy's Law? a) Laminar flow b) Incompressible fluid c) Turbulent flow d) Homogeneous porous medium", "mcq", 5),
            ("Derive the radial form of Darcy's Law for cylindrical coordinates.", "derivation", 20),
        ],
        "Relative Permeability": [
            ("Discuss the concept of relative permeability and its importance in multiphase flow analysis.", "essay", 15),
            ("Sketch typical oil-water relative permeability curves and explain the key features.", "essay", 15),
            ("Calculate the effective permeability to oil given: kr_o=0.6, k_abs=200mD.", "numerical", 10),
            ("Explain hysteresis effects in relative permeability curves.", "essay", 12),
            ("Compare laboratory methods for measuring relative permeability (steady-state vs unsteady-state).", "essay", 18),
        ],
        "Material Balance": [
            ("Derive the general material balance equation for a solution gas drive reservoir.", "derivation", 25),
            ("Using material balance, calculate OOIP given: current pressure, initial pressure, and production data.", "numerical", 20),
            ("Discuss how material balance can be used to identify reservoir drive mechanisms.", "essay", 15),
            ("A reservoir produces 5 MMstb of oil. Calculate the pressure drop using material balance (provide data).", "numerical", 18),
            ("Explain the tank model assumption in material balance and its limitations.", "essay", 12),
        ],
        "Well Testing": [
            ("Explain the principles of pressure buildup testing and its advantages over drawdown testing.", "essay", 15),
            ("Analyze a semi-log plot of pressure vs time and determine formation permeability.", "numerical", 20),
            ("Derive the expression for wellbore storage coefficient.", "derivation", 18),
            ("Discuss the concept of skin factor and its impact on well productivity.", "essay", 12),
            ("Calculate reservoir permeability from the following buildup test data: [provide data].", "numerical", 15),
        ],
        "Reservoir Simulation": [
            ("Explain the finite difference method used in reservoir simulation.", "essay", 15),
            ("Discuss the importance of history matching in reservoir simulation studies.", "essay", 12),
            ("Describe the steps involved in building a reservoir simulation model.", "essay", 18),
            ("Compare implicit vs explicit solution methods in reservoir simulation.", "essay", 15),
            ("What are the main challenges in simulating naturally fractured reservoirs?", "essay", 12),
        ],
        "Enhanced Oil Recovery": [
            ("Compare and contrast thermal and chemical EOR methods.", "essay", 20),
            ("Discuss the screening criteria for CO2 flooding in oil reservoirs.", "essay", 15),
            ("Explain the mechanism of polymer flooding and its benefits over waterflooding.", "essay", 15),
            ("Calculate the additional oil recovery expected from a waterflood project (provide data).", "numerical", 18),
            ("Evaluate the environmental considerations for implementing steam flooding.", "essay", 12),
        ],
        "Capillary Pressure": [
            ("Derive the Young-Laplace equation for capillary pressure.", "derivation", 18),
            ("Explain how capillary pressure affects fluid distribution in a reservoir.", "essay", 15),
            ("Calculate the height of the transition zone given capillary pressure data.", "numerical", 15),
            ("Discuss the relationship between wettability and capillary pressure.", "essay", 12),
            ("Describe the Leverett J-function and its applications.", "essay", 15),
        ],
        "Diffusivity Equation": [
            ("Derive the diffusivity equation from basic principles (continuity, Darcy's Law, compressibility).", "derivation", 25),
            ("Solve the diffusivity equation for radial flow with constant rate boundary condition.", "derivation", 22),
            ("Explain the physical meaning of hydraulic diffusivity.", "essay", 12),
            ("Calculate the time for pressure disturbance to reach 100ft from wellbore (provide data).", "numerical", 15),
            ("Discuss boundary conditions commonly used in solving the diffusivity equation.", "essay", 15),
        ],
    }
    
    # Generate exams for years 2020-2024
    for year in range(2020, 2025):
        output_path = f"test_data/exam_{year}.pdf"
        
        # Create PDF
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'ExamTitle',
            parent=styles['Heading1'],
            fontSize=20,
            textColor='darkblue',
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        question_style = ParagraphStyle(
            'Question',
            parent=styles['Normal'],
            fontSize=12,
            spaceAfter=20,
            spaceBefore=10
        )
        
        # Header
        story.append(Spacer(1, 0.5*inch))
        story.append(Paragraph(f"UNIVERSITY OF PETROLEUM STUDIES", title_style))
        story.append(Paragraph(f"PETROLEUM ENGINEERING 301", styles['Heading2']))
        story.append(Paragraph(f"Final Examination - {year}", styles['Heading2']))
        story.append(Spacer(1, 0.3*inch))
        story.append(Paragraph("Time Allowed: 3 Hours", styles['Normal']))
        story.append(Paragraph("Total Marks: 100", styles['Normal']))
        story.append(Spacer(1, 0.5*inch))
        
        # Instructions
        story.append(Paragraph("<b>INSTRUCTIONS:</b>", styles['Heading3']))
        story.append(Paragraph("• Answer ALL questions", styles['Normal']))
        story.append(Paragraph("• Show all working for numerical problems", styles['Normal']))
        story.append(Paragraph("• State all assumptions clearly", styles['Normal']))
        story.append(Spacer(1, 0.5*inch))
        
        # Select questions for this year
        # Strategy: Each year tests 6-8 topics with varying question types
        topics_this_year = random.sample(list(question_bank.keys()), k=random.randint(6, 8))
        
        question_number = 1
        total_marks = 0
        
        for topic in topics_this_year:
            # Select 1-2 questions from this topic
            num_questions = random.randint(1, 2)
            questions = random.sample(question_bank[topic], k=min(num_questions, len(question_bank[topic])))
            
            for q_text, q_type, marks in questions:
                # Format question
                question_text = f"<b>Question {question_number}.</b> {q_text}"
                if marks:
                    question_text += f" <b>[{marks} marks]</b>"
                
                story.append(Paragraph(question_text, question_style))
                story.append(Spacer(1, 0.3*inch))
                
                question_number += 1
                total_marks += marks
        
        # Add space for answers
        story.append(PageBreak())
        story.append(Paragraph("<b>END OF EXAMINATION</b>", title_style))
        
        # Build PDF
        doc.build(story)
        print(f"✅ Generated: {output_path}")
        print(f"   Questions: {question_number - 1}")
        print(f"   Total marks: {total_marks}")
        print(f"   Topics: {', '.join(topics_this_year)}")
        print()

if __name__ == "__main__":
    print("="*60)
    print("GENERATING MOCK EXAM PAPERS")
    print("="*60)
    print()
    
    generate_mock_exams()
    
    print("="*60)
    print("✅ ALL EXAM PAPERS GENERATED!")
    print("="*60)
    print("\nFiles created in test_data/ directory:")
    print("  - exam_2020.pdf")
    print("  - exam_2021.pdf")
    print("  - exam_2022.pdf")
    print("  - exam_2023.pdf")
    print("  - exam_2024.pdf")