import gradio as gr
from utils import generate_wellness_plan

# Example inputs (from synthetic health data inspired by web search context)
examples = [
    ["Recent blood work: LDL 130 mg/dL, HDL 45 mg/dL, fasting glucose 100 mg/dL, vitamin D 20 ng/mL. Fitness tracker: steps avg 4000, sleep 6h with interruptions. Goal: improve cardiovascular health and energy."],
    ["Sleep logs: 5 nights with <6.5h sleep, wake frequency 3x/night. Stress scale: 7/10. Diet: fast food 4x/week, low veggie intake. Want better sleep and stress management."],
    ["Doctor visit notes: mild iron deficiency, borderline high BP (135/85), recommend more aerobic exercise. Currently sedentary, desk job. Need a simple start plan."]
]

with gr.Blocks(title="Wellly: AI Wellness Plan Generator") as demo:
    gr.Markdown(
        """
        # Wellly 🏃‍♂️🥗
        **AI-powered personalized wellness plan generator** — Upload or paste your health data (blood work, fitness tracker, sleep logs, doctor notes) and get a custom weekly plan with nutrition tips, exercise routines, and lifestyle changes tailored to your profile. *Not a substitute for professional medical advice.*
        """
    )

    with gr.Row():
        health_input = gr.Textbox(
            label="Your Health Data",
            placeholder="Paste recent blood work, fitness tracker summary, sleep logs, or doctor visit notes...",
            lines=6,
            scale=3
        )
        with gr.Column(scale=1):
            generate_btn = gr.Button("Generate Plan 🚀", variant="primary")
            clear_btn = gr.Button("Clear")

    output = gr.Markdown(label="Your Wellness Plan", value="")

    generate_btn.click(
        fn=generate_wellness_plan,
        inputs=health_input,
        outputs=output
    )

    clear_btn.click(
        fn=lambda: ("", ""),
        inputs=[],
        outputs=[health_input, output]
    )

    gr.Examples(
        examples=examples,
        inputs=health_input,
        label="Try these examples",
        examples_per_page=3
    )

if __name__ == "__main__":
    demo.launch()
# recheck this
# good enough
# trying
# good enough
