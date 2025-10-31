import gradio as gr
import os
from dotenv import load_dotenv
from rag_engine import fetch_travel_info
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_plan(destination, days, budget, preferences, custom_request):
    """
    Generates a travel plan using the RAG engine and OpenAI.
    """
    # Construct the query
    query = (
        custom_request.strip()
        or f"Plan a {days}-day trip to {destination} with a budget of {budget}. Preferences: {preferences}."
    )

    # Fetch travel info
    context = fetch_travel_info(destination)

    # Create the prompt
    prompt = f"""
    You are a personalized travel planner. Use the following travel info:
    {context}

    User request: {query}
    Generate a detailed day-wise itinerary with food and cultural highlights.
    """

    # Get completion from OpenAI
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful travel assistant."},
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content

# Define the Gradio interface
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🤖 AI Travel Planner")
    gr.Markdown("Enter your travel details below and let AI craft the perfect itinerary for you!")

    with gr.Row():
        with gr.Column(scale=1):
            destination = gr.Textbox(label="📍 Destination")
            days = gr.Number(label="⏳ Number of Days", value=7)
            budget = gr.Textbox(label="💰 Budget (e.g., ₹50000)", value="₹50000")
            preferences = gr.Textbox(
                label="🎨 Preferences (e.g., museums, hiking, beaches)"
            )
            custom_request = gr.Textbox(
                label="📝 Custom Request (optional, overrides other fields)"
            )
            plan_button = gr.Button("✈️ Plan My Trip", variant="primary")

        with gr.Column(scale=2):
            result = gr.Markdown(label="✨ Your Itinerary")

    plan_button.click(
        generate_plan,
        inputs=[destination, days, budget, preferences, custom_request],
        outputs=result,
    )

if __name__ == "__main__":
    demo.launch()
