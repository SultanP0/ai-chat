import { useState, useEffect } from "react";

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetch("http://127.0.0.1:5000/messages")
      .then((res) => res.json())
      .then((data) => setMessages(data));
  }, []);

  function handleSend() {
    if (input.trim() === "") return;

    const userMessage = { id: Date.now(), role: "user", content: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setLoading(true);

    fetch("http://127.0.0.1:5000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: input }),
    })
      .then((res) => res.json())
      .then((data) => {
        const aiMessage = { id: Date.now() + 1, role: "assistant", content: data.reply };
        setMessages((prev) => [...prev, aiMessage]);
        setLoading(false);
      });
  }

  function handleClear() {
    fetch("http://127.0.0.1:5000/messages", { method: "DELETE" })
      .then((res) => res.json())
      .then(() => setMessages([]));
  }

  return (
    <div className="chat">
      <div className="header">
        <h1>AI Chat</h1>
        <button className="clear-button" onClick={handleClear}>
          Clear Chat
        </button>
      </div>

      <div className="messages">
        {messages.length === 0 && <p className="empty">Say hi to start chatting.</p>}

        {messages.map((msg) => (
          <div key={msg.id} className={msg.role === "user" ? "message user" : "message ai"}>
            {msg.content}
          </div>
        ))}

        {loading && <div className="message ai">AI is thinking...</div>}
      </div>

      <div className="input-row">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") handleSend();
          }}
          placeholder="Type a message..."
        />
        <button className="send-button" onClick={handleSend} disabled={loading}>
          Send
        </button>
      </div>
    </div>
  );
}

export default App;