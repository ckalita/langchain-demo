from dotenv import load_dotenv
import os
load_dotenv()  # Load environment variables from .env file

def main():
    print("Hello from langchain-demo!")
    #print("Loading environment variables from .env file..." + os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
