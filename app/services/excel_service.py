from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
import io

class ExcelService:
    def generate_excel_report(self, session_data: dict) -> io.BytesIO:
        wb = Workbook()
        ws = wb.active
        ws.title = "Interview Report"

        # --- Data Extraction ---
        summary = session_data.get("summary", {})
        evaluation = session_data.get("evaluation", {}) # May be needed if summary misses details
        
        job_role = session_data.get("job_role", "Unknown Role")
        matched_skills = session_data.get("matched_skills", [])
        
        # Skill Ratings
        # Try finding skill assessments in summary, else fall back to evaluation
        # Note: We need to ensure these flow to summary in nodes.py
        skill_assessments = summary.get("skill_assessments", evaluation.get("skill_assessments", {}))
        
        # General Feedback
        strengths = summary.get("strengths", evaluation.get("strengths", []))
        weaknesses = summary.get("weaknesses", evaluation.get("weaknesses", []))
        remarks_list = summary.get("interview_highlights", [])
        
        # Format strings
        strengths_str = "\n".join([f"- {s}" for s in strengths])
        improvements_str = "\n".join([f"- {w}" for w in weaknesses])
        remarks_str = summary.get("short_summary", "") + "\n\n" + "\n".join([f"- {r}" for r in remarks_list])

        # --- Headers ---
        headers = ["Role", "SL NO", "Skill Set", "Rating (out of 10)", "Strengths", "Areas to Improve", "Remarks"]
        
        # Header Style
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
        border_style = Side(style='thin')
        thin_border = Border(left=border_style, right=border_style, top=border_style, bottom=border_style)
        
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = thin_border

        # --- Rows ---
        # If no matched skills, just add one row to show the data
        skills_to_list = matched_skills if matched_skills else ["N/A"]
        
        start_row = 2
        end_row = start_row + len(skills_to_list) - 1
        
        for idx, skill in enumerate(skills_to_list):
            current_row = start_row + idx
            
            # SL NO
            ws.cell(row=current_row, column=2, value=idx + 1).border = thin_border
            
            # Skill Set
            ws.cell(row=current_row, column=3, value=skill).border = thin_border
            
            # Rating
            # Extract rating from skill_assessments
            rating = ""
            if skill in skill_assessments:
                rating = str(skill_assessments[skill].get("rating", "-"))
            ws.cell(row=current_row, column=4, value=rating).alignment = Alignment(horizontal="center")
            ws.cell(row=current_row, column=4).border = thin_border

        # --- Merging Cells ---
        # Helper to merge and set value/style
        def merge_and_set(col_idx, value, align_top=True):
            ws.merge_cells(start_row=start_row, start_column=col_idx, end_row=end_row, end_column=col_idx)
            cell = ws.cell(row=start_row, column=col_idx, value=value)
            cell.alignment = Alignment(horizontal="center", vertical="top" if align_top else "center", wrap_text=True)
            cell.border = thin_border
            # Apply border to all merged cells logic requires iterating, openpyxl does border on top-left of merge usually.
            # We can just let the top-left has style for now.

        # Job Role (Col 1)
        merge_and_set(1, job_role, align_top=False)
        
        # Strengths (Col 5)
        merge_and_set(5, strengths_str)
        
        # Areas to Improve (Col 6)
        merge_and_set(6, improvements_str)
        
        # Remarks (Col 7)
        merge_and_set(7, remarks_str)

        # --- Column Widths ---
        ws.column_dimensions['A'].width = 20
        ws.column_dimensions['B'].width = 8
        ws.column_dimensions['C'].width = 30
        ws.column_dimensions['D'].width = 15
        ws.column_dimensions['E'].width = 40
        ws.column_dimensions['F'].width = 40
        ws.column_dimensions['G'].width = 40

        # Save to buffer
        output = io.BytesIO()
        wb.save(output)
        output.seek(0)
        return output

excel_service = ExcelService()
