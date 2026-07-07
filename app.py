from flask import Flask, render_template, request
from nltk.corpus import wordnet


app=Flask(__name__)


@app.route("/",methods=["GET","POST"])
def index():
    word=""
    synonyms=set()
    antonyms=set()
    definition=[]

    if request.method=='POST':
        word=request.form["word"]


        for syn in wordnet.synsets(word):
            definition.append(syn.definition())
            for lemma in syn.lemmas():
                synonyms.add(lemma.name().replace("-"," "))
                if lemma.antonyms():
                    antonyms.add(lemma.antonyms()[0].name().replace("-"," "))
    return render_template("index.html",word=word,synonyms=sorted(synonyms),antonyms=sorted(antonyms),definition=definition)


if __name__=="__main__":
    app.run(debug=True)