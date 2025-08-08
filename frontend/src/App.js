import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [text, setText] = useState('');
  const [summary, setSummary] = useState('');

  const handleSummarize = async () => {
    const res = await axios.post("http://localhost:8000/summarize", { text });
    setSummary(res.data.summary);
  };

  return (
    <div className="App">
      <h1>EdTech Adaptive Platform</h1>
      <textarea value={text} onChange={(e) => setText(e.target.value)} />
      <button onClick={handleSummarize}>Summarize</button>
      <h2>Summary:</h2>
      <p>{summary}</p>
    </div>
  );
}

export default App;