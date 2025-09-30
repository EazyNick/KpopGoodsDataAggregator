from openai import OpenAI

# setx OPENAI_API_KEY "키 입력"
# vscode 종료
# 재실행
# echo %OPENAI_API_KEY%
# 가상환경 진입

client = OpenAI()

response = client.responses.create(
    model="gpt-4.1",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)