from app.graph.workflow import workflow

initial_state = {
    "review": "The app crashes every single time I try to upload a document. I have already reinstalled it twice, but nothing has changed. This is extremely frustrating."
}

res = workflow.invoke(initial_state)

print(res)
