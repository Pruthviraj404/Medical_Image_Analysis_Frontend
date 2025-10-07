from flask import Flask,render_template,jsonify,request
import requests

app=Flask(__name__)



@app.route('/')
def home():
    return render_template("index.html")



@app.route('/predict',methods=['POST'])
def predict():
    image_file=request.files.get('image')
    if image_file is None:
        return jsonify({"error":"No image uploaded"}),400
    
    fastapi_url = "http://135.235.154.77:8000/predict"

    files={

    'file':(image_file.filename,image_file.stream,image_file.mimetype)
     }


    try:
        response=requests.post(fastapi_url,files=files)
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
         print("Error contacting FastAPI:", e)
         return jsonify({"error":"Failed to connect to api server","details":str(e)}),500
    

    



if __name__=="__main__":
    app.run(debug=True)
