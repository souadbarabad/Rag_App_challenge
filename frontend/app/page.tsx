"use client";

import { useState } from "react";

export default function Home() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [loading, setLoading] = useState(false);

  const askQuestion = async () => {
    if (!question) return;

    setLoading(true);
    setAnswer("");
    setSources([]);

    const res = await fetch("http://localhost:8000/ask", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ question }),
    });

    const data = await res.json();

    setAnswer(data.answer);
    setSources(data.sources);
    setLoading(false);
  };

  return (
    <main style={{ maxWidth: 700, margin: "50px auto", fontFamily: "Arial" }}>
      <h1>RAG Document Chat : </h1>

      <textarea 
        rows="4"
        style={{ width: "100%", padding: 10 }}
        placeholder="Ask a question about the document..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button
        onClick={askQuestion}
        style={{ marginTop: 10, padding: "10px 20px" }}
      >
        {loading ? "Thinking..." : "Ask"}
      </button>

      {answer && (
        <div style={{ marginTop: 30 }}>
          <h3 style={{color: "red"}}>Answer : </h3>
          <p>{answer}</p>
          <br/>
          <hr></hr>
          <br/>
          <h4>Sources :</h4>
          <ul>
            {sources.map((source, index) => (
              <li key={index}>{source}</li>
            ))}
          </ul>
        </div>
      )}
    </main>
  );
}
