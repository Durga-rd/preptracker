from flask import Flask,jsonify,request
import main
from utils.database import past_results

app=Flask(__name__)


@app.route('/analyze-resume',methods=['POST'])
def main_analyzer():
    try:
        if request.is_json:
            data=request.get_json()
            if not data:
                return jsonify({"error":"Empty Json"}),400
            resume_text=data.get("resume_text")
            if not resume_text:
                return jsonify({"error":"resume text field is required"}),400
        elif "file" in request.files:
            file=request.files["file"]
            if file.filename=="":
                return jsonify({"error":"No file selected"}),400
            if not file.filename.endswith(".txt"):
                return jsonify({"error":"only .txt files are allowed"}),400
            resume_text=file.read().decode("utf-8")
        else:
            return jsonify({"error":"Invalid input.(only json or .txt files are accepted"}),400
        result=main.analyze_resume(resume_text)
        return jsonify(result),200
    except ValueError as e:
        return jsonify({"error":str(e)}),400
    except Exception as e:
        return jsonify({"error":str(e)}),500

@app.route('/past-analysis',methods=['GET'])
def get_analysis():
    success,result=past_results()
    if success:
        return jsonify({
            "result":result
        }),200
    else:
        return jsonify({
            "error":result
        }),500

@app.route('/resume-score',methods=['GET'])
def get_data():
    return jsonify({
        "message":"Resume analyzer is running"
    }),200

@app.errorhandler(404)
def handle_not_found(e):
    return jsonify({
        "message":"The requested route does not exist"
        }), 404

if __name__=="__main__":
    app.run(debug=True)