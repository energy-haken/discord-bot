import discord
from discord.ext import commands
from generation_type import GenerationType  # Import the generation type
from model_handler import ModelHandler  # Import the model handler
import asyncio
from PIL import Image
import io  # Import io for in-memory file handling

model_handler = ModelHandler()  # Initialize the model handler

print(f"Available models after initialization: {model_handler.available_models}")  # Add logging

def setup(bot):
    @bot.tree.command(name="generate_image", description="(prompt, *generate an image from the prompt you enter*)")
    async def generate_image(interaction: discord.Interaction, prompt: str):
        try:
            await interaction.response.defer()  # Acknowledge the interaction immediately

            if model_handler.parameters["selected_model"] is None:
                # Automatically select the only available model if there is only one
                if len(model_handler.available_models) == 1:
                    model_name = next(iter(model_handler.available_models))
                    print(f"Automatically selecting model: {model_name}")  # Add logging
                    model_handler.update_parameters({"selected_model": model_name})
                    print(f"Selected model: {model_handler.parameters['selected_model']}")  # Add logging
                else:
                    print("No model selected. Available models:", model_handler.available_models)  # Add logging
                    await interaction.followup.send("No model selected. Please select a model first.")
                    return

            print(f"Using model: {model_handler.parameters['selected_model'].model_name}")  # Add logging
            
            # Ensure the model is active
            if not model_handler.is_active:
                print("Model is not active. Activating model...")  # Add logging
                model_handler.__load_model()
                print("Model activated.")  # Add logging

            # Run the image generation in a separate thread to avoid blocking
            loop = asyncio.get_event_loop()
            img_data = await loop.run_in_executor(None, model_handler.generate, prompt)
            
            if not img_data or img_data[0] == "error":
                print("Error generating image data:", img_data)  # Add logging
                await interaction.followup.send("Error generating image.")
                return

            print("Image data generated successfully")  # Add logging
            img = Image.fromarray(img_data[0])  # Convert the generated image data to a PIL image
            img_byte_arr = io.BytesIO()
            img.save(img_byte_arr, format='PNG')
            img_byte_arr.seek(0)
            await interaction.followup.send(file=discord.File(fp=img_byte_arr, filename='generated_image.png'))
        except Exception as e:
            print(f"Error: {e}")  # Add logging
            await interaction.followup.send(f"Error: {e}")

    # No need to add commands manually, they are registered with the decorator