from llm.model import generate_response

print("Starting Gemini API test...")

prompt = "Explain Large Language Models in simple terms."

try:
    print("Sending prompt to Gemini...")

    answer = generate_response(
        prompt=prompt,
        system_instruction="You are an AI teacher. Explain concepts simply.",
        temperature=0.7,
        max_tokens=300
    )

    print("\n--- GEMINI RESPONSE ---\n")
    print(answer)

except Exception as error:
    print("\n--- ERROR ---")
    print(type(error).__name__, ":", error)