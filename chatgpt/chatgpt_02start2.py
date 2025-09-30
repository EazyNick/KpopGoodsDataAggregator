from openai import OpenAI

client = OpenAI()

input_text = "인공지능에 대해 한 줄로 알려 줘"
response = client.responses.create(
    model="gpt-4.1-mini",
    input= input_text
)
print(response.output_text)
print("="*50)
print(response.model_dump_json(indent=2))
