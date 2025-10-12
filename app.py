import gradio as gr
import utils

# Load model and data columns at startup
utils.load_saved_artifacts()

# Prediction function (wrapper around utils)
def predict_house_price(total_sqft, location, area_type, bhk, bath, balcony):
    try:
        price = utils.price_predict(
            float(total_sqft),
            int(bath),
            int(balcony),
            int(bhk),
            location,
            area_type
        )
        return f"Estimated Price: {price:.2f} Lakhs ₹"
    except Exception as e:
        return f"Error: {str(e)}"

# Dropdown values from your utils
locations = utils.get_location_name()
area_types = ["Super built-up Area", "Built-up Area", "Plot Area", "Carpet Area"]  # adjust if different

# Define Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("# 🏠 House Price Prediction")
    with gr.Row():
        total_sqft = gr.Number(label="Total Sqft", value=1000)
        bhk = gr.Number(label="BHK", value=2)
        bath = gr.Number(label="Bathrooms", value=2)
        balcony = gr.Number(label="Balconies", value=1)

    with gr.Row():
        location = gr.Dropdown(choices=locations, label="Location")
        area_type = gr.Dropdown(choices=area_types, label="Area Type")

    output = gr.Textbox(label="Prediction")

    predict_btn = gr.Button("Predict Price")
    predict_btn.click(
        fn=predict_house_price,
        inputs=[total_sqft, location, area_type, bhk, bath, balcony],
        outputs=output
    )

# Run Gradio app
if __name__ == "__main__":
    demo.launch()
