from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

interaction =client.interactions.create(
    model="gemini-helium",
    input="tell me a joke about AI in 1 line")
print(interaction.output_text)