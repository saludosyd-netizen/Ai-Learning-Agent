from openai import OpenAI
from rag.vector_store import search

client = OpenAI(api_key="YOUR_API_KEY")

SYSTEM_PROMPT = '''
你是一个大学课程 AI 助教。
你必须：
1. 使用 Chain-of-Thought 逐步推理
2. 优先引用课程资料
3. 对难点进行解释
4. 用学生能理解的方式回答
'''

def answer_question(question):
    contexts = search(question)
    knowledge = "\n\n".join(contexts)

    prompt = f'''
课程资料：
{knowledge}

问题：
{question}

请逐步推理并回答。
'''

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content