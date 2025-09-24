from agent.fantasy_agent import build_agent
import os

def main():
    print("Hello from fantasy-agent!")

    init_state = {
        "response": "",
        "data_file": os.getenv("data_file")
    }

    agent = build_agent()
    result = agent.invoke(init_state)

    return result

if __name__ == "__main__":
    # prompt = "Build me a fantasy football lineup"
    main()
