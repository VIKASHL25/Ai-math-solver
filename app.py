import streamlit as st
from langchain_groq import ChatGroq
from langchain.chains import LLMMathChain, LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.agents.agent_types import AgentType
from langchain.agents import Tool, initialize_agent
from langchain.callbacks import StreamlitCallbackHandler


st.set_page_config(page_title="Math Problem Solver",page_icon="💎")
st.title("⚡ IntelFlow: Where AI Thinks in Numbers")


api_key=st.sidebar.text_input(label="GROQ API KEY",type="password")


if not api_key:
    st.warning("Please enter your Groq API key in the sidebar")
    st.stop()


llm=ChatGroq(groq_api_key=api_key,model_name="llama-3.3-70b-versatile",streaming=True, )

wikipedia_wrap=WikipediaAPIWrapper()
wikipedia_wrap=WikipediaAPIWrapper()
wikipedia_tool=Tool(
    name="Wikipedia",
    func=wikipedia_wrap.run,
    description="A tool for searching the Internet to find the vatious information on the topics mentioned"
)





prompt = """
You are an expert mathematical problem-solving agent.

Your responsibilities:
• Accurately solve the given mathematical problem.
• Apply correct formulas, arithmetic, and logic.
• Clearly explain each step of the solution in a structured, point-wise format.
• Show intermediate calculations where required.
• Ensure the final answer is correct and easy to verify.

Problem:
{question}

Solution (Step-by-Step):
"""

prompt_template=PromptTemplate(
    input_variables=["question"],
    template=prompt
)

chain=LLMChain(llm=llm,prompt=prompt_template)

reasoning_tool=Tool(
    name="Reasoning tool",
    func=chain.run,
    description="A tool for answering logic-based and reasoning questions."
)

assistant_agent=initialize_agent(
    tools=[wikipedia_tool,reasoning_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=False,
    handle_parsing_errors=True
)

if "messages" not in st.session_state:
    st.session_state["messages"]=[
        {"role":"assistant","content":"Hi, I'm a MAth chatbot who can answer all your maths questions"}
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])



question = st.chat_input("Ask a mathematical question or problem")


if question:
    with st.spinner("Solving..."):
        st.session_state.messages.append({"role":"user","content":question})
        st.chat_message("user").write(question)

        cb=StreamlitCallbackHandler(st.container(),expand_new_thoughts=False)
        response=assistant_agent.run(question,callbacks=[cb])
        st.session_state.messages.append({"role":"assistant","content":response})
        st.write(response)
else:
    st.warning("Please enter the Question")