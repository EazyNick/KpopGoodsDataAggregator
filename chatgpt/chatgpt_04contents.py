from openai import OpenAI
import pandas as pd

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
    df = pd.read_csv('daumnews.csv')
    df['contents'] = df['title']+' '+df['summary']
    contents_text = df['contents'].str.cat(sep=" : ")

    print(contents_text)

    input_text = "다음 뉴스 내용을 3줄로 요약해줘 in English: " + contents_text
    output_text = call_chatgpt(input_text)
    print("요청:", input_text)
    print("응답:", output_text)
