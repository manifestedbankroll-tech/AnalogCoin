from Flask import Flask, request, jsonify
app=Flask(__name__)
@app.route ("/", methods=["POST"])  
def webhook(): 
    data: request.get_json() 
"return" 
jsonify: ({'status':'success'}), 200
if__name__==__main__ 
app.run() 

