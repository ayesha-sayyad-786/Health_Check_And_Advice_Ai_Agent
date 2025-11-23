import json
from core.gemini_client import GeminiClient
from prompts.system_prompts import HEALTH_AGENT_SYSTEM_PROMPT

class HealthAnalysisAgent:
    """
    Analyzes structured health data and generates general health advice
    and recommendations based on the system prompt rules.
    """
    def __init__(self, gemini_client: GeminiClient):
        self.gemini_client = gemini_client

    def analyze_and_advise(self, health_data: dict) -> str:
        """
        Generates the health advice based on the collected health data.

        Args:
            health_data: A dictionary containing the structured health information.

        Returns:
            A string containing the generated health advice.
        """
        print("\nHealth Analysis Agent: Aapki jaankari ka vishleshan kiya ja raha hai... (Analyzing your information...)")

        # Construct a comprehensive prompt for Gemini
        # This prompt tells Gemini to act as the core Health Check & Advice Agent
        # and follow all its rules for analysis, advice, and safety.
        full_prompt = f"""
        {HEALTH_AGENT_SYSTEM_PROMPT}

        You have received the following structured health information from the user:
        {json.dumps(health_data, indent=2)}

        Now, please act as the 'Health Check & Advice Agent' and generate your response.
        Follow ALL the core behavior, safety rules, and output format rules described in your system prompt.

        Specifically:
        1.  Start by summarizing the user's situation in simple language.
        2.  Then, give a very general explanation of what kinds of issues these symptoms could be related to, in a high-level way.
        3.  Next, provide safe self-care and lifestyle guidance where appropriate.
        4.  Finally, clearly advise when the situation sounds potentially serious or urgent and strongly recommend seeing a doctor, clinic, or hospital immediately.

        Remember: STRICTLY adhere to all safety rules (NO diagnosis, NO prescriptions).
        Output ONLY the natural language paragraphs as requested.
        """
        
        advice = self.gemini_client.generate_text(full_prompt)
        print("Health Analysis Agent: Vishleshan poora ho gaya hai. (Analysis complete.)")
        return advice

if __name__ == '__main__':
    # This is for testing the HealthAnalysisAgent directly.
    try:
        # Dummy health data for testing
        dummy_health_data = {
            "age": "35",
            "gender": "female",
            "main_symptom": "fever",
            "duration": "2 days",
            "intensity": "moderate",
            "chronic_conditions": "none",
            "recent_events": "none",
            "medicines_taken": "Paracetamol (2 times)"
        }
        
        print("--- Running HealthAnalysisAgent Test ---")
        gemini_client = GeminiClient()
        analysis_agent = HealthAnalysisAgent(gemini_client)
        
        health_advice = analysis_agent.analyze_and_advise(dummy_health_data)
        
        print("\n\n--- Generated Health Advice ---")
        print(health_advice)
            
    except Exception as e:
        print(f"An error occurred in the test run: {e}")
