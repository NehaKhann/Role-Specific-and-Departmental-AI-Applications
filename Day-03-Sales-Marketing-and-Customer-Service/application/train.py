"""Train the two small models before deployment and export portable JSON weights."""
import csv
import json
import sys
from pathlib import Path
from zipfile import ZipFile

from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data import FEATURES, training_leads

OUTPUT=Path(__file__).resolve().parents[1]/"data"

def save(name,data):
    (OUTPUT/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf8")

def evaluate(y,p,prob):
    return {"accuracy":accuracy_score(y,p),"f1":f1_score(y,p),
            "roc_auc":roc_auc_score(y,prob),"matrix":confusion_matrix(y,p,labels=(0,1)).tolist(),
            "test_size":len(y)}

def train_leads():
    rows=list(training_leads())
    with (OUTPUT/"synthetic_lead_training.csv").open("w",newline="",encoding="utf8") as fp:
        writer=csv.writer(fp);writer.writerow((*FEATURES,"converted"));writer.writerows(rows)
    x,y=[row[:-1] for row in rows],[row[-1] for row in rows]
    a,b,c,d=train_test_split(x,y,test_size=.25,random_state=360,stratify=y)
    model=make_pipeline(StandardScaler(),LogisticRegression(random_state=360)).fit(a,c)
    baseline=DummyClassifier(strategy="most_frequent").fit(a,c)
    standard,lr=model.steps[0][1],model.steps[1][1]
    metrics=evaluate(d,model.predict(b),model.predict_proba(b)[:,1])
    metrics.update(baseline_accuracy=accuracy_score(d,baseline.predict(b)),train_size=len(a))
    save("lead_model.json",{"mean":standard.mean_.tolist(),"scale":standard.scale_.tolist(),
         "weights":lr.coef_[0].tolist(),"intercept":float(lr.intercept_[0]),"metrics":metrics})

def train_sentiment(archive):
    sentences={}
    with ZipFile(archive) as source:
        for name in source.namelist():
            if name.endswith(("amazon_cells_labelled.txt","imdb_labelled.txt","yelp_labelled.txt")):
                for row in source.read(name).decode("utf-8-sig",errors="replace").splitlines():
                    if "\t" in row:
                        text,label=row.rsplit("\t",1)
                        if label in {"0","1"}:
                            sentences.setdefault(text.strip().casefold(),set()).add(int(label))
    rows=[(text,next(iter(labels))) for text,labels in sorted(sentences.items()) if text and len(labels)==1]
    a,b,c,d=train_test_split([x[0] for x in rows],[x[1] for x in rows],test_size=.20,random_state=360,
                             stratify=[x[1] for x in rows])
    model=make_pipeline(TfidfVectorizer(ngram_range=(1,2),min_df=2),LogisticRegression(random_state=360)).fit(a,c)
    vec,lr=model.steps[0][1],model.steps[1][1]
    weight={term:[float(vec.idf_[i]),float(lr.coef_[0][i])] for term,i in sorted(vec.vocabulary_.items())}
    metrics=evaluate(d,model.predict(b),model.predict_proba(b)[:,1])
    metrics.update(train_size=len(a))
    save("sentiment_model.json",{"terms":weight,"intercept":float(lr.intercept_[0]),"metrics":metrics})

if __name__=="__main__":
    train_leads()
    train_sentiment(sys.argv[1])
