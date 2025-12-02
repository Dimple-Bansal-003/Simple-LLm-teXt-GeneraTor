from flask import Flask,render_template,request,jsonify
import google.generativeai as genai

app = Flask(__name__)

google_api_key = "Your api key here."

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/generate",methods=['POST'])
def generate():
    data = request.json
    prompt = data.get('Your prompt')
    if not prompt:
        return jsonify ({"err":"Empty Prompt"}),400
    
    try:
        client = genai.Client(google_api_key)
        response = client.models.generate_content(
            model = "gemini-2.5-flash",
            content = prompt
        )
        text = response.choices[0].text.strip()
        return jsonify({'text':text})
    except Exception as e:
        return jsonify({"error":"str{e}"}),500
    
    if __name__=="__main__":
        app.run(debug=True)
