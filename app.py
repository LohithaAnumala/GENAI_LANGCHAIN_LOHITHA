from flask import Flask, request, jsonify
from utils.pdf_loader import load_and_split_pdfs
from utils.qa_chain import create_qa_chain

app = Flask(__name__)

docs = load_and_split_pdfs("data/sample.pdf")
qa_chain = create_qa_chain(docs)

@app.route("/chat", methods=["POST"])
def chat():
    question = request.json.get("question")
    answer = qa_chain.run(question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
