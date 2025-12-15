# ui.py

import gradio as gr
from config import AVAILABLE_MODELS
from backend import chat_with_ollama, export_history_to_file

def build_interface():
    with gr.Blocks(theme=gr.themes.Soft(primary_hue="blue", secondary_hue="purple")) as demo:
        gr.Markdown("## 🤖 Local AI Assistant (Ollama + Gradio)")
        gr.Markdown(
            "Running locally with Ollama. Your messages stay on this machine. "
            "Choose a model and answer style, chat below, and export the conversation if needed."
        )

        with gr.Row():
            model_dropdown = gr.Dropdown(
                choices=AVAILABLE_MODELS,
                value=AVAILABLE_MODELS[0],
                label="Model",
            )
            style_radio = gr.Radio(
                choices=["Concise", "Detailed"],
                value="Concise",
                label="Answer style",
            )

        # Main chat interface
        chat = gr.ChatInterface(
            fn=chat_with_ollama,
            title="Local LLM Assistant",
            additional_inputs=[model_dropdown, style_radio],
        )

        # Export controls
        export_button = gr.Button("Export chat to .txt")
        export_status = gr.Markdown()

        export_button.click(
            fn=export_history_to_file,
            inputs=[chat.chatbot],
            outputs=[export_status],
        )

    return demo
