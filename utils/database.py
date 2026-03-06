import pyodbc
from utils.config import conn_str
def add_data(data):
    try:
        conn=pyodbc.connect(conn_str)
        cursor=conn.cursor()
        query="""insert into analysis(CandidateName,WordCount,MatchedSkills,MatchScore,FuzzyScore,Locations,Organizations,Warnings)
                values(?,?,?,?,?,?,?,?)"""

        params=(data['candidate_name'],
            data['word_count'],
            ", ".join(data['matched_skills']),
            data['match_score'],
            data['fuzzy_match_score'],
            ", ".join(data['entities']['locations']),
            ", ".join(data['entities']['organizations']),
            ", ".join(data['warnings']))
        cursor.execute(query,params)
        conn.commit()
        cursor.close()
        return True, "Data saved"
    except Exception as e:
        print(f"error:{e}")
        return False,str(e)

def past_results():
    try:
        conn=pyodbc.connect(conn_str)
        cursor=conn.cursor()
        query="select * from analysis"
        cursor.execute(query)
        rows=cursor.fetchall()
        results = []
        for row in rows:
            results.append({
                "candidate_name": row[1],
                "match_score": row[4],
                "fuzzy_match_score": row[5],
            })
        conn.close()
        return True,results

    except Exception as e:
        return False,str(e)
