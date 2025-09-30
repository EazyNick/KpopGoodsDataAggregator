# chatgpt_conn.py

from openai import OpenAI

client = OpenAI()

def call_chatgpt(input_text, model_name = "gpt-4.1-mini"):
    try:
        response = client.responses.create(
            model=model_name,
            input= input_text
        )
        
        return response.output_text
    
    except Exception as e:
        print(f"[ERROR] ChatGPT 호출 중 예외 발생: {e}")
        return "오류가 발생했습니다."


if __name__ == "__main__":
    input_text = "인공지능에 대해 한 줄로 알려 줘"
    output_text = call_chatgpt(input_text)
    print("요청:", input_text)
    print("응답:", output_text)
