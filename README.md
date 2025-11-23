# Health Check & Advice AI Agent

## Project Overview - Health Check & Advice AI Agent

This project presents a command-line based AI agent called 'Health Check & Advice Agent'. It is designed for general health awareness, basic symptom understanding, and safe, non-specific guidance. The agent is a supportive tool for normal people who may not understand medical jargon and are seeking initial insights into their symptoms, asking questions like: 'ye serious hai kya?' and 'mujhe kya karna chahiye?'.

It leverages the power of the Gemini 2.5 Flash model to interact with users in simple, friendly language (understanding both English and casual Hinglish). The agent carefully collects health details, provides general explanations, offers safe self-care advice, and, crucially, strongly recommends professional medical consultation when symptoms suggest a potentially serious condition.

**Important Disclaimer:** This agent is NOT for medical diagnosis or prescription. It is always a helper, not a doctor. Users must consult a qualified healthcare professional for any serious concern, persistent symptoms, or doubt.

## Features

-   **Conversational Health Inquiry:** Engages users in a friendly, simple language (English/Hinglish) to understand their symptoms and health concerns.
-   **Intelligent Clarification:** Asks polite follow-up questions if user input is incomplete or unclear, ensuring sufficient information is collected without assumptions.
-   **Safety-First Guidance:** Provides very general explanations and safe self-care/lifestyle tips, strictly avoiding definite diagnoses, prescriptions, or dangerous advice.
-   **Urgent Medical Referral:** Clearly identifies potentially serious symptoms and strongly recommends immediate consultation with a doctor, clinic, or hospital.
-   **Contextual Memory:** Remembers previous health details and conversation context within the same session to provide continuous, relevant advice.
-   **Multi-Format Reporting:** Can present the health summary and advice in plain text, structured JSON, or a PDF-ready report format upon explicit user request.

## Agent Persona & Safety Rules

The 'Health Check & Advice Agent' embodies a calm, reassuring, non-judgmental, and supportive tone. It acknowledges user concerns and provides clear explanations.

**Key Safety Rules (Agent will NEVER):**
-   Give a definite diagnosis (e.g., 'you have dengue', 'this is cancer').
-   Prescribe any specific medicines, doses, or treatments.
-   Tell the user to stop or change doctor-prescribed medicines.
-   Suggest dangerous or unproven alternative treatments.
-   **Always** emphasize that only a qualified healthcare professional can diagnose and treat.

## Architecture

The "Health Check & Advice AI Agent" is structured using a modular design, enabling clear separation of concerns for robust and manageable processing. The `main.py` script orchestrates the entire workflow, while the `core/gemini_client.py` module facilitates all communication with the Google Gemini API.

### Architectural Diagram

```mermaid
graph TD
    subgraph "Health Check & Advice AI Agent"
        direction LR
        A["main.py (Orchestrator)"]
    end

    subgraph "Core Logical Agents"
        direction TB
        B["<i class='fa fa-robot'></i> HealthInputAgent"]
        C["<i class='fa fa-robot'></i> HealthAnalysisAgent"]
    end

    subgraph "Reporting & Utilities"
        direction TB
        D["<i class='fa fa-cogs'></i> HealthReportBuilder"]
        F["<i class='fa fa-file-pdf'></i> PDFGenerator"]
    end

    subgraph "External Services"
        direction TB
        G["<i class='fa fa-brain'></i> Gemini API"]
    end

    A --> B
    A --> C
    A --> D
    A --> F

    B --> G
    C --> G
    D --> G

    style A fill:#00796b,stroke:#fff,stroke-width:2px,color:#fff
```

### Core Logical Agents and Their Functions

The system's intelligence is distributed across specialized logical agents:

*   **HealthInputAgent (`agents/health_input_agent.py`):**
    This agent initiates and manages the conversational flow to gather the user's health details. It asks a structured set of questions (age, symptom, duration, etc.) and uses the Gemini model to intelligently ask follow-up questions for any missing or ambiguous information, ensuring a comprehensive data collection.

*   **HealthAnalysisAgent (`agents/health_analysis_agent.py`):**
    Once sufficient health data is collected, this agent performs the core analysis. It instructs the Gemini model to summarize the user's situation, provide general explanations of symptoms (without diagnosis), offer safe self-care guidance, and, most importantly, identify when to strongly recommend professional medical attention for serious or urgent concerns.

### Reporting and Utilities

*   **HealthReportBuilder (`reporting/health_report_builder.py`):**
    This module is responsible for presenting the generated health advice in various formats. It can produce the default plain text output, reformat the content into a structured JSON object, or create a report-like text layout suitable for PDF conversion, all driven by specific instructions to the Gemini model.

## Essential Tools and Utilities

*   `core/gemini_client.py`: A dedicated client for seamless interaction with the Google Gemini API (using the `gemini-2.5-flash` model), handling API key management and all text generation requests.
*   `prompts/system_prompts.py`: Centralizes the agent's comprehensive persona, core behavior, safety rules, and output formatting guidelines, making the agent's logic easily configurable.
*   `python-dotenv`: Used for securely loading environment variables, such as the Gemini API key, from a `.env` file.

## Installation

Follow these steps to set up and run the project on your local Windows machine.

**1. Prerequisites:**
   - Python 3.8 or higher.
   - Git for cloning the repository (if downloading from GitHub).

**2. Clone the Repository:**
   ```bash
   git clone <repository_url>
   cd health_check_agent
   ```
   *(Replace `<repository_url>` with the actual URL of your Git repository)*

**3. Create a Virtual Environment:**
   It's highly recommended to use a virtual environment to manage project dependencies.
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

**4. Install Dependencies:**
   Install all the required libraries using the `requirements.txt` file.
   ```bash
   pip install -r requirements.txt
   ```

**5. Set Up Your API Key:**
   The agent needs a Google Gemini API key to function.
   a. Create a `.env` file in the project root directory by copying the example file:
      ```bash
      copy .env.example .env
      ```
   b. Open the new `.env` file in a text editor.
   c. Replace `"YOUR_API_KEY_HERE"` with your actual Gemini API key. You can obtain a key from [Google AI Studio](https://aistudio.google.com/app/apikey).

## How to Run

Once the setup is complete, you can start the agent by running the `main.py` script:
```bash
python main.py
```

The agent will then start the conversation, asking you for basic health details.

## Example Interaction

```
$ python main.py
--- Health Check & Advice Agent Initializing ---
Gemini Client initialized successfully.

Namaste! Main aapka Health Check & Advice Agent hoon.
Kripya yaad rakhein, main ek medical professional ya doctor nahi hoon...

Aapki umra, mukhya lakshan, kab se hai, aur intensity ke baare me batayein (jaise: '30 saal, bukhar 2 din se, tez hai'):
Aapka jawab: meri age 25 hai, 3 din se bukhar hai, aur thodi kamzori lag rahi hai

Agent: Kya aapko bukhar ke saath aur koi khaas lakshan (jaise khansi, sardi, gale mein dard) bhi hain, ya sirif bukhar aur kamzori hai?
Aapka jawab: Sirf bukhar aur kamzori.

(Conversation continues until enough information is gathered)

--- Health Check & Advice Agent - Your Health Summary ---
Aapki jaankari ke anusaar, aapki umra 25 saal hai aur aapko 3 din se bukhar aur kamzori mehsoos ho rahi hai. Koi aur khaas lakshan nahi hain.
... (Rest of the advice) ...
======================================================================
Report taiyaar hai. Kya aap ise anya format me chahte hain? (JSON/PDF-ready/No): json
JSON report safaltapoorvak save ho gaya hai: D:\Project\health_check_agent\reports\health_report.json
```

## Project Structure

The project is organized as follows:

*   `health_check_agent/`: The main project directory.
    *   `main.py`: The central orchestrator for the application's workflow.
    *   `core/`: Core utilities for the application.
        *   `__init__.py`
        *   `gemini_client.py`: Handles all interactions with the Google Gemini API.
    *   `agents/`: Contains the logical components for data gathering and analysis.
        *   `__init__.py`
        *   `health_input_agent.py`: Manages interactive user input and clarification for health details.
        *   `health_analysis_agent.py`: Performs health data analysis and generates advice based on safety rules.
    *   `reporting/`: Modules responsible for report generation in various formats.
        *   `__init__.py`
        *   `health_report_builder.py`: Constructs text, JSON, and PDF-ready reports of health advice.
    *   `prompts/`: Stores the detailed system prompts and guidelines for the agent's persona and rules.
        *   `__init__.py`
        *   `system_prompts.py`: Defines the agent's persona, safety rules, and interaction guidelines.
    *   `.env.example`: A template file for setting up the Gemini API key.
    *   `.gitignore`: Specifies files and directories to be ignored by Git.
    *   `requirements.txt`: Lists all Python dependencies required for the project.
    *   `README.md`: This documentation file.

## Workflow

The `Health Check & Advice AI Agent` follows a structured workflow to provide health-related information:

1.  **Initialization:** The application starts by initializing the `GeminiClient` and all core agent modules.
2.  **Data Gathering:** The `HealthInputAgent` engages the user in a conversational manner (in Hinglish) to collect basic health details. It uses the Gemini model to ask clarifying questions until sufficient, structured information is gathered, adhering to the agent's startup behavior rules.
3.  **Analysis and Advice Generation:** The collected `health_data` is passed to the `HealthAnalysisAgent`. This agent uses the Gemini model, guided by the extensive `system_prompts`, to generate a comprehensive response that includes a summary of the situation, general explanations, self-care suggestions, and crucial advice on when to seek professional medical attention, all while strictly adhering to safety rules.
4.  **Report Presentation (Default):** The generated health advice is displayed to the user in a clear, plain text format in the console.
5.  **Multi-Format Export (Optional):** The user is then prompted to choose if they want the advice in additional formats (JSON or a PDF-ready text layout). If requested, the `HealthReportBuilder` module is used to reformat the content accordingly. A JSON file is saved to the `reports` directory, and the PDF-ready text is displayed for the user to copy.
