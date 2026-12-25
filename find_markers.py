script_path = r'c:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\build_student_format_project_report_docx.py'

with open(script_path, 'r', encoding='utf-8') as f:
    text = f.read()

s_marker = 'add_h1("6. Report(with valid date)")'
pos1 = text.find(s_marker)
print('pos1:', pos1)

e_marker = 'add_h1("7. Conclusion, Limitations & Suggestion")'
pos2 = text.find(e_marker)
print('pos2:', pos2)

if pos1 != -1 and pos2 != -1:
    print('Found both! Slice length:', pos2 - pos1)
