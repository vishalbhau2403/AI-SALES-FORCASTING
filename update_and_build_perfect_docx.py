import os
from pathlib import Path

script_path = r'c:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\build_formatted_project_report_docx.py'

with open(script_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Exact TOC content matching the user request
exact_toc_code = '''    toc_content = [
        ("1",
         "Introduction\\n"
         "1.1 Overview of the Project\\n"
         "1.2 Objective of the Project\\n"
         "1.3 Scope of the Project\\n"
         "1.4 Problem Definition\\n"
         "1.5 Existing System\\n"
         "1.6 Limitations of Existing System\\n"
         "1.7 Proposed System\\n"
         "1.8 Advantages of Proposed System\\n"
         "1.9 Feasibility Study (Technical, Operational, Economic)",
         "1"),

        ("2",
         "System Analysis\\n"
         "2.1 Requirements Analysis\\n"
         "2.2 Software Requirement Specification (SRS)\\n"
         "2.3 Functional Requirements\\n"
         "2.4 Non-Functional Requirements\\n"
         "2.5 System Environment\\n"
         "2.6 Use Case Diagram\\n"
         "2.7 Data Flow Diagrams (DFD)\\n"
         "2.8 Entity Relationship Diagram (ER Diagram)",
         "5"),

        ("3",
         "System Design\\n"
         "3.1 Database Design\\n"
         "3.2 Input Design\\n"
         "3.3 Output Design\\n"
         "3.4 UML Diagrams (Class, Sequence, Activity)",
         "9"),

        ("4",
         "System Implementation\\n"
         "4.1 Technology Used\\n"
         "4.2 Module Description\\n"
         "4.3 Algorithms Used\\n"
         "4.4 Code Snippets / Screenshots\\n"
         "4.5 Testing Methods (Optional)",
         "14"),

        ("5",
         "Report (with Valid Dates)\\n"
         "6.1 Output Screenshots\\n"
         "6.2 Comparison with Existing System",
         "18"),

        ("6",
         "Conclusion and Future Scope\\n"
         "7.1 Conclusion\\n"
         "7.2 Limitations\\n"
         "7.3 Future Enhancements",
         "26"),

        ("7",
         "References\\n"
         "8.1 Books\\n"
         "8.2 Websites / Online Resources\\n"
         "8.3 Research Papers",
         "28"),

        ("8",
         "Appendix\\n"
         "A: Source Code Appendix\\n"
         "B: User Manual Appendix\\n"
         "C: Installation Guide Appendix\\n"
         "D: Additional Screenshots / Reports",
         "30")
    ]'''

# Replace the toc_content block
import re
pattern = r'toc_content\s*=\s*\[.*?\]\n'
if re.search(pattern, text, re.DOTALL):
    text = re.sub(pattern, exact_toc_code + '\n', text, flags=re.DOTALL)
    print("Updated toc_content matched and replaced successfully!")
else:
    print("Regex for toc_content did not match!")

with open(script_path, 'w', encoding='utf-8') as f:
    f.write(text)

print("build_formatted_project_report_docx.py updated successfully.")
