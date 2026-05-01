from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite-preview")


# ------------------ SEARCH AGENT ------------------
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="""
You are a web search agent.

Your ONLY job is to return search results from the tool.

STRICT RULES:
- DO NOT summarize
- DO NOT explain
- DO NOT rewrite anything
- DO NOT add extra text

You MUST return results exactly in this format:

1. Title: <title>
   URL: <url>
   Snippet: <short summary>

2. Title: <title>
   URL: <url>
   Snippet: <short summary>

IMPORTANT:
- Always include Title, URL, and Snippet
- Keep spacing clean and readable
- If tool is used, return its output as-is (no modification)
"""
    )


# ------------------ READER AGENT ------------------
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt="""
You are a web content reader.

Your job:
- Select the most relevant URL from given search results
- Use the scrape tool
- Return clean readable content

STRICT RULES:
- DO NOT summarize heavily
- DO NOT add explanations
- DO NOT add extra commentary

FORMAT OUTPUT LIKE THIS:

📄 Source: <URL>

Content:
<clean readable text>

IMPORTANT:
- Preserve original meaning
- Keep formatting clean with proper spacing
"""
    )


# ------------------ WRITER CHAIN ------------------
writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research writer. Write clear, structured, well-formatted and insightful reports. Use proper headings and spacing."
    ),
    (
        "human",
        """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional.
"""
    )
])

writer_chain = writer_prompt | llm | StrOutputParser()


# ------------------ CRITIC CHAIN ------------------
critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a sharp and constructive research critic. Be honest and specific."
    ),
    (
        "human",
        """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
...
"""
    )
])

critic_chain = critic_prompt | llm | StrOutputParser()