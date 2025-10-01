from flask import Flask,render_template,request

app =Flask(__name__)

@app.route('/')
def welcome():
    return render_template ("welcome.html")

@app.route('/index',methods=["GET"])
def index():
    return render_template("index.html")

"""@app.route("/submit",methods=["GET","POST"])
def submit():
    if request.method=="POST":
        name=request.form["name"]
        return f"hello {name}"
    return render_template("form.html")"""

@app.route("/sucsess/<int:score>")
def sucsess(score):
    res=""
    if score>50:
        res = "pass"
    else:
        res = "fail"
    return render_template("resualt.html",resualt=res)

@app.route("/sucsessres/<int:score>")
def sucsessres(score):
    res=""
    if score>50:
        res= "passed"
    else:
        res= "faild"
    exp={"score":score,"res":res}

    return render_template("resualt1.html",resualt=exp)

@app.route("/sucsessif/<int:scoure>")
def sucsessif(scoure):

    return render_template("resualt.html",resualt=scoure)


@app.route("/fail/<int:scoure>")
def fail(scoure):

    return render_template("resualt.html",resualt=scoure)

@app.route("/submit",methods=["GET","POST"])
def submit():
    total_score=0
    if request.method=='POST':
        science=float(request.form['science'])
        maths=float(request.form['maths'])
        c=float(request.form['c'])
        data_science=float(request.form['datascience'])

        total_score=(science+maths+c+data_science)/4
    else:
        return render_template('getresult.html')
    return redirect(url_for('successres',score=total_score))
@app.route("/about")
def about():
    return render_template('about.html')
if __name__=="__main__":
    app.run(debug=True)