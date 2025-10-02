import numpy as np
import joblib
import pandas as pd
import requests
from sklearn.metrics.pairwise import cosine_similarity

def create_embedding(text_list):
    r = requests.post(
        "http://localhost:11434/api/embed", json ={
            "model" : "bge-m3",
            "input" : text_list
        }
    )

    embedding = r.json()["embeddings"]
    return embedding

def  inference(prompt):
    r = requests.post(
        "http://localhost:11434/api/generate", json ={
            # "model" : "deepseek-r1",
            "model" : "llama3.2",
            "prompt" : prompt,
            "stream" : False
        }
    )

    response = r.json()
    print(response)
    return response


df = joblib.load('embeddings.joblib')
incoming_query = input("Ask a question: ")
question_embedding = create_embedding([incoming_query])[0]

# Find similarities of question_embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding'].shape))
similarities = cosine_similarity(np.vstack(df['embedding'].values), [question_embedding]).flatten()
# print(similarities)
top_results = 5
max_indx = similarities.argsort()[::-1][0:3]  # Get indices of top 3 similar chunks
# print(max_indx)
new_df = df.iloc[max_indx]
# print(new_df[["title", "text", "number"]])

prompt = f'''
I am teaching python from scratch using 100 Days of Python course. Here are the video subtitle
chunks containing video title, video number, start time in seconds, end time in seconds,
the text at that time:

{new_df[["title", "number", "start", "end", "text"]].to_json(orient="records")}
-----------------------------------------------------------------------------------------------
"{incoming_query}"
User asked this question releated to the video chunks, you have to answer where and how much
content is taught in which video(in which video and at what timestamp) and guide the user to go
to that particular video. If user asks unreleated question, tell hime that you can only answer
questions releated to course content.
'''
with open("prompt.txt", "w") as f:
    f.write(prompt)

response = (inference(prompt))["response"]
print(response)

with open("response.txt", "w") as f:
    f.write(response)

# for index, item in new_df.iterrows():
#     print(index, item["title"], item["number"], item["text"], item["start"], item["end"])