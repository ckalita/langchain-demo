import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()  # Load environment variables from .env file


def main():
    print("Hello from langchain-demo!")
    # print("Loading environment variables from .env file..." + os.environ.get("OPENAI_API_KEY"))

    information = """Zubeen Garg (Assamese pronunciation: [zubin ɡɑːɹɡ]; 18 November 1972 – 19 September 2025) was an Indian musician, singer, composer, songwriter, instrumentalist, actor, director, filmmaker, poet and philanthropist who primarily worked and sang in the Assamese, Bengali, and Hindi-language films and music industries.[1] He had also sung in 40 other languages and dialects, including Bishnupriya Manipuri, Adi, Boro, Dimasa, English, Goalpariya, Gujarati, Kannada, Karbi, Malayalam, Marathi, Mising, Nepali, Bhojpuri, Odia, Sanskrit, Sindhi, Tamil, Telugu, Tiwa and Urdu.[2][3][4]

    Garg was a multi-instrumentalist and played many instruments including anandalahari, dhol, dotara, drums, guitar, harmonica, harmonium, mandolin, keyboard, tabla, and various percussion instruments.[5] He was regarded as one of the influential musicians in Assam, and was reportedly the highest-paid singer in Assam.[6][7] Over a career spanning 33 years, he recorded over 38,000 songs.[8][9][10][11] """

    summary_template = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    #llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.2)
    llm = ChatOllama(model="gemma3:4b", temperature=0.2)

    chain = summary_prompt_template | llm

    response = chain.invoke({"information": information})
    print(response.content)


if __name__ == "__main__":
    main()
