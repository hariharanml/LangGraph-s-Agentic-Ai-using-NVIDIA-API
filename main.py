from agent.graph import app

if __name__ == "__main__":
    task = input("Enter task: ")
    result = app.invoke({"input": task})
    print("\n> Task result:")
    print(result["output"])
