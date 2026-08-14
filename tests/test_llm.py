from src.llm_client import customizer_model

print("Testing openai...")

response = customizer_model.invoke(
    """
Return ONLY this JSON object:

{"status":"working"}
"""
)

print("\n===== RESPONSE =====")
print(response.content)