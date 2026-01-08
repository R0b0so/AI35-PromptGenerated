from config import GEMINI_API_KEY; from google import genai; import configparser


Gemini_Client = genai.Client(api_key=GEMINI_API_KEY)

def generate_response(prompt):
    response = Gemini_Client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
    return response.candidates[0].content.parts[0].text

def silly_prompt():
    print("Welcome to the AI prompt Engineering")

    vague_prompt = input("Enter a vague prompt please. (ex: Tell me about AI)")
    vague_response = generate_response(vague_prompt); print(vague_response)

    specific_prompt = input("Now enter a specific promt please. (ex. explain how AI works inside AI chatbots.)")
    specific_response = generate_response(specific_prompt); print(specific_response)

    contextual_prompt = input("Now add context to your specific prompt please. (ex. explain how AI was a big advancement inside chatbots.)")
    contextual_prompt = generate_response(contextual_prompt); print(contextual_prompt)

if __name__ == "__main__":
    silly_prompt()