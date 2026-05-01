from agent import build_search_agent, build_reader_agent, writer_chain, critic_chain
from dotenv import load_dotenv
load_dotenv()

def run_research_pipeline(topic : str)-> dict:
    state = {}
    
    #search agent working
    print("\n"+" ="*50)
    print("step 1 - search agent is working.....")
    print("="*50)
    
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user",f"Find recent and relible information about : {topic}")]
    })
    state['search_results'] = search_result["messages"][-1].content[0]['text']
    
    print("search Result :",state["search_results"])
    
    #reader agent working
    print("\n"+" ="*50)
    print("step 2 - search agent is scraping top resources.....")
    print("="*50)
    
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages":[("user",
            f"Based on the following search result about '{topic}'"
            f"pick the most relavent URL and scrape it for deeper content\n\n"
            f"Search Results :\n{state['search_results'][:800]}"
        )]
    })
    
    state['scraped_content'] = reader_result['messages'][-1].content[0]['text']
    
    print("Scraped Content :\n",state['scraped_content'])
    
    #write chain
    print("\n"+" ="*50)
    print("step 3 - Writer is drafting the report.....")
    print("="*50)
    
    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )
    
    state['report'] = writer_chain.invoke({
        "topic" : topic,
        "research":research_combined
    })
    
    print("\nFinal Report : ",state['report'])
    
    #critic report
    print("\n"+" ="*50)
    print("step 4 - critic is reviwing the report.....")
    print("="*50)
    
    state['feedback'] = critic_chain.invoke({
        'report' :state['report']
    })
    
    print("\nCritic Report :",state['feedback'])
    
    return state

if __name__ == "__main__":
    topic = input("\nEnter the research topic: ")
    run_research_pipeline(topic)