from fpdf import FPDF
import os

class PDFGenerator:
    """
    Generates a PDF report from a text string.
    """
    def generate_pdf(self, text_report: str, user_name: str) -> str:
        """
        Creates a PDF file from the text report content.

        Args:
            text_report: The string content of the report.
            user_name: The name of the user, used for the filename.

        Returns:
            The path to the saved PDF file.
        """
        print(" -> PDF report banaya ja raha hai... (Generating PDF report...)")
        
        pdf = FPDF()
        pdf.add_page()

        # Add a Unicode font and set it. Fall back to Arial if not found.
        try:
            pdf.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
            pdf.set_font('DejaVu', '', 10)
        except Exception:
            print(" -> Warning: DejaVu font not found. Falling back to Arial. Special characters might not render correctly.")
            pdf.set_font('Arial', '', 10)
        
        # Sanitize text for non-Unicode fonts
        sanitized_report = text_report.encode('latin-1', 'replace').decode('latin-1')

        # Report Title
        pdf.set_font_size(16)
        pdf.cell(0, 10, f"Health Summary Report for: {user_name}", ln=True, align='C')
        pdf.ln(10)

        # Report Body
        pdf.set_font_size(10)
        pdf.multi_cell(0, 5, sanitized_report)

        # Create a 'pdf' directory if it doesn't exist
        if not os.path.exists('pdf'):
            os.makedirs('pdf')

        # Generate a clean filename
        safe_user_name = "".join(x for x in user_name if x.isalnum() or x in " _-").strip()
        filename = f"pdf/Health_Report_{safe_user_name}.pdf"
        
        try:
            pdf.output(filename)
            final_path = os.path.abspath(filename)
            print(f"PDF report safaltapoorvak save ho gaya hai: {final_path}")
            return final_path
        except Exception as e:
            error_message = f"PDF report save nahi ho saka. Error: {e}"
            print(error_message)
            return error_message
