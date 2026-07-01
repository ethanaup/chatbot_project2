from flask import Flask,request
app=Flask(__name__)
responses={'hi':'Hello!','bye':'Goodbye!','help':'How can I help?'}
@app.route('/',methods=['GET','POST'])
def home():
    if request.method=='POST':
        msg=request.form['msg'].lower()
        reply=responses.get(msg,"You entered: "+msg)
        return f"<h3>{reply}</h3><a href='/'>Back</a>"
    return "<h2>Chatbot 3</h2><form method='post'><input name='msg'><button>Send</button></form>"
app.run()
