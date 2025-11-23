import os
import json
from core.gemini_client import GeminiClient
from agents.health_input_agent import HealthInputAgent
from agents.health_analysis_agent import HealthAnalysisAgent
from reporting.health_report_builder import HealthReportBuilder
from reporting.pdf_generator import PDFGenerator
from prompts.system_prompts import HEALTH_AGENT_NAME

def main():
    """
    The main function to run the Health Check & Advice Agent.
    """
    health_data = {}
    health_advice = ""
    report_builder = None

    try:
        # 1. Initialization
        print(f"--- {HEALTH_AGENT_NAME} Initializing ---")
        gemini_client = GeminiClient()
        
        # Initialize Agents
        input_agent = HealthInputAgent(gemini_client)
        analysis_agent = HealthAnalysisAgent(gemini_client)
        
        # --- Main Workflow ---
        
        # 2. Data Gathering
        health_data = input_agent.gather_health_details()
        if not health_data:
            print("Health data could not be gathered. Exiting.")
            return

        # 3. Analysis and Advice Generation
        health_advice = analysis_agent.analyze_and_advise(health_data)

        # 4. Report Building (Default Text Output)
        report_builder = HealthReportBuilder(gemini_client, health_data, health_advice)
        
        user_name = health_data.get("name", "User")
        print("\n" + "="*70)
        print(f"                  {HEALTH_AGENT_NAME} - Health Summary for {user_name}")
        print("="*70)
        print(health_advice)
        print("="*70)

        # --- Optional Formats ---
        
        while True:
            choice = input("\nReport taiyaar hai. Kya aap ise anya format me chahte hain? (JSON/PDF/No): ").lower()
            
            if choice == 'json':
                json_report_str = report_builder.build_json_report()
                
                # Use name for the report if available
                safe_name = "".join(x for x in user_name if x.isalnum() or x in " _-").strip() or "report"
                filename = f"health_report_{safe_name}.json"
                
                if not os.path.exists('reports'):
                    os.makedirs('reports')
                filepath = os.path.join('reports', filename)
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(json_report_str)
                
                final_path = os.path.abspath(filepath)
                print(f"JSON report safaltapoorvak save ho gaya hai: {final_path}")

            elif choice == 'pdf':
                pdf_ready_text = report_builder.build_pdf_ready_report()
                pdf_generator = PDFGenerator()
                pdf_path = pdf_generator.generate_pdf(pdf_ready_text, user_name)
                print(f"PDF generation status: {pdf_path}")

            elif choice in ['no', 'n', 'exit', 'quit']:
                print("Dhanyavaad! Apka din shubh ho! (Thank you! Have a good day!)")
                break
            else:
                print("Aमान्य vikalp. Kripya 'JSON', 'PDF', ya 'No' me se chunein. (Invalid option. Please choose 'JSON', 'PDF', or 'No'.)")

    except ValueError as ve:
        print(f"\nConfiguration Error: {ve}")
        print("Kripya .env file me GEMINI_API_KEY sahi se set karein. (Please set GEMINI_API_KEY correctly in .env file.)")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Kripya ek baar fir se try karein. (Please try again.)")

if __name__ == '__main__':
    main()
