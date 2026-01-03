# from dotenv import load_dotenv
import os
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')


import streamlit as st

st.title("_AI 시인_ :sunglasses:")

title = st.text_input("시의 주제를 입력하세요", "단풍")
st.write("시의 주제", title)


llm = init_chat_model(
    # Kwargs passed to the model:
    "gpt-4o-mini",
    api_key=api_key
)

# result = llm.invoke('Hello')

# 프롬프트 템플릿 생성
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant"), 
    ("user", "{input}")
    
    ])
# llm, prompt 있어 chain 사용 가능 (chain 연산 기록을 pipe 로 진행)
# chain = prompt | llm # prompt가 llm에게 요청
# result = chain.invoke({"input": "안녕하세요"})
# print(result.content)

# 문자열 출력 파서 # 문자열 형태로 내보내는
output_parser = StrOutputParser()

if st.button('시 작성'):
    with st.spinner("Wait for it..."):
        #LLM 체인 구성
        chain = prompt | llm | output_parser
        result = chain.invoke({'input':f'{title}에 대한 시를 생성해줘'})
        st.write(result)

