from flask import Flask, render_template, request
from model.nli_model import predict_entailment

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        premise = request.form["premise"]
        hypothesis = request.form["hypothesis"]
        if premise and hypothesis:
            result = predict_entailment(premise, hypothesis)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
