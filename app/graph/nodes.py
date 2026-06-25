from typing import Literal
from app.models import DiagnosisSchema
from app.utils.llm import quick_model, diagnosis_model
from app.prompts import ReviewPrompts
from app.states import ReviewState


def find_sentiment(state: ReviewState):
    prompt = ReviewPrompts.sentiment(state)
    try:
        res = quick_model.invoke(prompt)
    except Exception as e:
        print(type(e))
        print(e)
        return

    return {"sentiment": res.content.strip().lower()}


def check_sentiment(
    state: ReviewState,
) -> Literal["positive_response", "run_diagnosis"]:
    if state["sentiment"] == "positive":
        return "positive_response"
    else:
        return "run_diagnosis"


def positive_response(state: ReviewState):
    prompt = ReviewPrompts.positive_response(state)
    res = quick_model.invoke(prompt).content
    return {"response": res}


def run_diagnosis(state: ReviewState):
    prompt = ReviewPrompts.diagnosis(state)
    st_model = diagnosis_model.with_structured_output(DiagnosisSchema)
    res = st_model.invoke(prompt)
    return {"diagnosis": res.model_dump()}


def negative_response(state: ReviewState):
    prompt = ReviewPrompts.negative_response(state)
    response = diagnosis_model.invoke(prompt)
    return {"response": response.content}
