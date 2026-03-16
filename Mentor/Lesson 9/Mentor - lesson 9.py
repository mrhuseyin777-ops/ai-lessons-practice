import json
import google.genai as genai
from pydantic import BaseModel

client=genai.Client(api_key="AIzaSyCW0DcRRTwITSRbUTDXZuNH9mFFromLS_s")

vector_vacancy=[0.9,0.7,0.5] #[Python,SoftSkill,ExperienceYears]
min_experience=3
min_similarity=0.5

class AIResponse(BaseModel):
    status:str
    answer:str

def calculate_vectors(vector1,vector2):
    if len(vector1)!=len(vector2):return 0
    score=0
    for i in range(len(vector1)):
        score+=vector1[i]*vector2[i]
    return score

def get_ai_feedback(candidate_name,skills,model_name="gemini-flash-latest"):
    shorted_list=list(skills)[:3]

    prompt=f"Namizəd {candidate_name} bu bacarıqlara malikdir : {shorted_list}.Ona 3 motivasiya mesajı ver."

    try:
        response=client.models.generate_content(
            model=model_name,
            contents=prompt
        )

        return response.text
    except Exception:
        return "AI-sorgulara cavab vermir."

def process_ats():
    try:
        with open ("candidate_datas.json","r",encoding="utf-8") as outfile:
            candidate_datas=json.load(outfile)

    except FileNotFoundError:
        return "File 'candidate.json' tapilmadi"

    shortened_list=[]
    logs=[]

    for c in candidate_datas:
        name=c["name"]
        experience_years=c["experience_years"]

        if experience_years < min_experience:
            logs.append(f"{name} Tecrubesi azdir")
            continue

        candidate_vector=[0.8,0.6,0.5]
        similarity_score=calculate_vectors(vector_vacancy,candidate_vector)

        if similarity_score>min_similarity:
            print(f"{name} Analiz edilir ....")
            shortened_list.append(f"{name} kecdi - Score {similarity_score}")

            netice={
                "name":name,
                "score":similarity_score,
                "ai_comment":get_ai_feedback(c["name"],c["skills"])
            }

            shortened_list.append(f"{netice}")

        else:
            logs.append(f"{name} Score asagidir")

    with open ("result.json","w",encoding="utf-8") as outfile:
        json.dump(shortened_list,outfile,indent=4,ensure_ascii=False)

    with open ("log.txt","a",encoding="utf-8") as f:
        f.write("\n --- Gelen Musahibler --- \n")
        for line in logs:
            f.write(line+"\n")

    print("Ish bitdi")



if __name__ == "__main__":
    candidate_datas=[
        {"name":"Hüseyn Hüseynov","experience_years":7,"skills":["Python","Spring","Flutter"]},
        {"name": "Murad Əliyev", "experience_years": 5, "skills": ["Java", "Spring", "Flutter"]},
        {"name": "Elcan Məmmədov", "experience_years": 1, "skills": ["Java", "Python"]},
        {"name": "Nail Ömərov", "experience_years": 3, "skills": ["Django", "Python"]},
    ]

    with open ("candidate_datas.json","w",encoding="utf-8") as outfile:
        json.dump(candidate_datas,outfile,indent=4,ensure_ascii=False)

process_ats()