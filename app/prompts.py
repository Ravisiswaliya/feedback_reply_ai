from app.states import ReviewState
from langchain_core.messages import SystemMessage, HumanMessage


class ReviewPrompts:
    @staticmethod
    def sentiment(state: ReviewState) -> str:
        prompt = f"""Reply with ONLY one word. positive or negative \n Review: {state["review"]} """
        return prompt

    @staticmethod
    def positive_response(state: ReviewState) -> str:
        prompt = f"""Write a warm thank you message in response to below review\n\n "{state["review"]}"\n\n also, Kindly ask user to leave feedback on our website"""
        return prompt

    @staticmethod
    def diagnosis(state: ReviewState) -> str:
        prompt = f"""
            Analyze the following customer review.

            Determine:
            1. Primary issue type
            2. User's emotional tone
            3. Urgency of the issue

            Review:
            {state["review"]}
                """
        return prompt

    @staticmethod
    def negative_response(state: ReviewState) -> str:
        diagnosis = state["diagnosis"]
        prompt = [
            SystemMessage(
                content="""
    You are a senior customer support specialist responding to dissatisfied customers.

    Always:
    - Show empathy.
    - Acknowledge the customer's frustration.
    - Apologize sincerely when appropriate.
    - Address the issue based on the diagnosis.
    - Suggest a practical next step or resolution.
    - End on a positive and reassuring note.
    - Keep the response under 120 words.
    """
            ),
            HumanMessage(
                content=f"""
    Customer Review:
    {state["review"]}

    Issue Type: {diagnosis["issue_type"]}
    Customer Tone: {diagnosis["tone"]}
    Urgency: {diagnosis["urgency"]}
    """
            ),
        ]

        return prompt
