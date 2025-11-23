import json
from core.gemini_client import GeminiClient
from prompts.system_prompts import HEALTH_AGENT_SYSTEM_PROMPT, INITIAL_QUESTIONS

class HealthInputAgent:
    """
    Handles gathering and structuring initial health data from the user.
    Uses Gemini to clarify incomplete or ambiguous information.
    """
    def __init__(self, gemini_client: GeminiClient):
        self.gemini_client = gemini_client
        self.health_data = {} # Stores collected health information
        self.conversation_history = [] # To maintain context for Gemini

    def gather_health_details(self) -> dict:
        """
        Interactively gathers health details from the user, including follow-up questions.
        """
        print("\nNamaste! Main aapka Health Check & Advice Agent hoon.")
        print("Kripya yaad rakhein, main ek medical professional ya doctor nahi hoon aur koi bhi dawai ya ilaaj nahi bata sakta.")
        print("Di gayi jaankari sirf सामान्य salah ke liye hai.\n")
        print(INITIAL_QUESTIONS)

        # Use a dictionary to store answers to specific questions for easier processing
        current_answers_map = {
            "age": None,
            "gender": None,
            "main_symptom": None,
            "duration": None,
            "intensity": None,
            "chronic_conditions": None,
            "recent_events": None,
            "medicines_taken": None
        }
        
        # We'll use a single text input from the user to get initial details,
        # then let the LLM drive clarification.
        initial_user_input = input("Aapka naam, umar, mukhya lakshan, kab se hai, aur intensity ke baare me batayein (jaise: 'Aapka nam , umar, bukhar 2 din se, tez hai'):\n")
        
        self.conversation_history.append({"role": "user", "parts": [initial_user_input]})

        # The core loop for clarification
        # We'll use Gemini to guide the process of getting structured data
        return self._clarify_and_structure_data(initial_user_input)

    def _clarify_and_structure_data(self, initial_input: str) -> dict:
        """
        Uses Gemini to analyze the full conversation history, ask for clarification,
        and structure the data. It continues until Gemini outputs a structured JSON.
        """
        print("\nDhanyavaad! Main di gayi jaankari ko samajhne ki koshish kar raha hoon...")

        while True:
            # Format the entire conversation history for the prompt
            conversation_str = ""
            for turn in self.conversation_history:
                role = "User" if turn['role'] == 'user' else "Agent"
                conversation_str += f"{role}: {turn['parts'][0]}\n"

            # Create a more robust prompt that focuses on the entire conversation
            clarification_prompt = f"""
            {HEALTH_AGENT_SYSTEM_PROMPT}

            You are the InputAgent component. Your goal is to collect essential health information from the user by analyzing the conversation so far.

            **Full Conversation History:**
            ---
            {conversation_str}
            ---

            **Your task:**
            1.  Review the **Full Conversation History** to understand what has already been asked and answered.
            2.  Identify what required information is still missing. The required fields are: `name`, `age`, `gender`, `main_symptom`, `duration`, `intensity`, `chronic_conditions`, `recent_events`, `medicines_taken`.
            3.  **If information is still missing or unclear:** Formulate a single, simple, polite follow-up question in Hinglish to get the NEXT piece of missing information. Do NOT repeat questions for information the user has already provided in the conversation.
            4.  **If all required information has been collected:** Do NOT ask any more questions. Instead, output a JSON object containing the structured health data. The JSON should have keys: "name", "age", "gender" (can be "not specified"), "main_symptom", "duration", "intensity", "chronic_conditions", "recent_events", "medicines_taken". Infer values from the conversation. For fields where no information was provided, use "none" or "not applicable".

            **Your Response Format (VERY IMPORTANT):**
            -   **If you need to ask a follow-up question:** ONLY output the question text. Do not add any other text.
            -   **If you have all information:** ONLY output the final JSON object, enclosed in ```json ... ```.

            Analyze the conversation and proceed.
            """

            gemini_response = self.gemini_client.generate_text(clarification_prompt)
            gemini_response = gemini_response.strip()

            if gemini_response.startswith("```json"):
                try:
                    json_str = gemini_response.split('```json\n')[1].split('\n```')[0]
                    self.health_data = json.loads(json_str)
                    print("\nSaari zaroori jaankari mil gayi hai. Dhanyavaad!")
                    return self.health_data
                except (json.JSONDecodeError, IndexError) as e:
                    print(f"Error parsing JSON from agent. Retrying... Details: {e}")
                    # If parsing fails, we add the error to the history and let the loop continue
                    self.conversation_history.append({"role": "assistant", "parts": "[JSON Parsing Error]"})
                    continue
            else:
                # Gemini returned a follow-up question
                print(f"\nAgent: {gemini_response}")
                user_input = input("Aapka jawab: ")
                # Update conversation history for the next loop
                self.conversation_history.append({"role": "assistant", "parts": [gemini_response]})
                self.conversation_history.append({"role": "user", "parts": [user_input]})


if __name__ == '__main__':
    try:
        # Dummy test setup
        from core.gemini_client import GeminiClient
        print("--- Running HealthInputAgent Test ---")
        gemini_client = GeminiClient()
        input_agent = HealthInputAgent(gemini_client)
        final_health_data = input_agent.gather_health_details()
        print("\n--- Final Structured Health Data ---")
        print(json.dumps(final_health_data, indent=4))
    except Exception as e:
        print(f"An error occurred in the test run: {e}")
