# ⚡ IntelFlow: Math Problem Solver Agent

IntelFlow is an advanced AI-powered mathematical problem-solving agent built with **Streamlit**, **LangChain**, and **Groq**. It leverages the power of the **Llama-3.3-70b-versatile** model to solve complex mathematical problems and integrates **Wikipedia** for supplemental information search.

##  Features

- **Advanced Math Solver**: utilizes a sophisticated Chain of Thought (CoT) reasoning engine to solve math problems step-by-step.
- **Wikipedia Integration**: seamlessly searches Wikipedia to provide context or data needed for solving problems.
- **Interactive Chat Interface**: user-friendly chat interface powered by Streamlit.
- **Secure API Key Handling**: ensures your Groq API key is kept partial and secure during the session.

##  Tech Stack

- **[Streamlit](https://streamlit.io/)**: For building the interactive web application.
- **[LangChain](https://www.langchain.com/)**: For orchestrating the LLM agents and tools.
- **[Groq](https://groq.com/)**: For high-speed LLM inference (Llama-3.3-70b).
- **[Wikipedia API](https://pypi.org/project/wikipedia/)**: For fetching external knowledge.

##  Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd MathProblemSolverAgent
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # On Windows:
    .\venv\Scripts\activate
    # On macOS/Linux:
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

##  Usage

1.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```

2.  **Enter your API Key:**
    - The app will prompt you to enter your **Groq API Key** in the sidebar. This is required for the agent to function.

3.  **Ask Questions:**
    - Type your mathematical question or problem in the chat input at the bottom (e.g., *"What is the derivative of x^2 + 5x?"* or *"Search Wikipedia for Newton's laws and explain the second law mathematically"*).
    - The agent will use its reasoning tools or Wikipedia search to provide a comprehensive answer.


