from langchain_ollama import ChatOllama


import logging
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S")

logger = logging.getLogger(__name__)

def main():
    logger.info("main function start here")
    
    llm = ChatOllama(
        model="llama3.2:1b",
        temperature=0.6,
        num_predict=100,
        # other params...
    )

    messages = [
        (
            "system",
            "You are an elite creative strategist and brainstorming partner. Your goal is to help me generate innovative, out-of-the-box ideas, push past creative blocks, and refine rough concepts into brilliant realities.",
        ),
        ("human", "Write 10 names for a candle shop."),
    ]

    # ai_msg = llm.invoke(messages)
    # print("ai_msg obj", ai_msg)
    # print(ai_msg.content)

    for chunk in llm.stream(messages):
        print(chunk.content, end="", flush=True)

if  __name__ == "__main__":
    main()