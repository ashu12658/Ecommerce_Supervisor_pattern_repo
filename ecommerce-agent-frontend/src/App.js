import React, { useState } from "react";

function App() {

  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [threadId, setThreadId] = useState(null);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {

    if (!message.trim()) return;

    const userMessage = { role: "user", text: message };
    setMessages(prev => [...prev, userMessage]);

    setLoading(true);

    try {

      const response = await fetch("http://127.0.0.1:8000/order", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          message: message,
          thread_id: threadId
        })
      });

      const data = await response.json();

      setThreadId(data.thread_id);

      const botMessage = {
        role: "bot",
        text: data.response
      };

      setMessages(prev => [...prev, botMessage]);

    } catch (err) {

      setMessages(prev => [
        ...prev,
        { role: "bot", text: "⚠️ Server error" }
      ]);

    }

    setMessage("");
    setLoading(false);
  };

  const handleKey = (e) => {
    if (e.key === "Enter") sendMessage();
  };

  return (

    <div style={styles.page}>

      <div style={styles.app}>

        <div style={styles.header}>
          <h2>E-Commerce AI Assistant</h2>
          <span style={styles.tag}>Supervisor Agent</span>
        </div>

        <div style={styles.chatBox}>

          {messages.length === 0 && (
            <div style={styles.placeholder}>
              Ask to place an order, check price, or shipping
            </div>
          )}

          {messages.map((msg, i) => (
            <div
              key={i}
              style={msg.role === "user" ? styles.userMsg : styles.botMsg}
            >
              {msg.text}
            </div>
          ))}

          {loading && (
            <div style={styles.loading}>Processing order...</div>
          )}

        </div>

        <div style={styles.inputArea}>

          <input
            type="text"
            placeholder="Example: Order Nike shoes with express shipping"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            onKeyDown={handleKey}
            style={styles.input}
          />

          <button onClick={sendMessage} style={styles.button}>
            Send
          </button>

        </div>

      </div>

    </div>
  );
}

const styles = {

  page: {
    height: "100vh",
    background: "linear-gradient(135deg,#020617,#0f172a,#1e293b)",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    fontFamily: "Inter, sans-serif"
  },

  app: {
    width: "900px",
    height: "80vh",
    background: "#0f172a",
    borderRadius: "14px",
    display: "flex",
    flexDirection: "column",
    boxShadow: "0 25px 60px rgba(0,0,0,0.6)"
  },

  header: {
    padding: "20px",
    borderBottom: "1px solid #1e293b",
    display: "flex",
    justifyContent: "space-between",
    color: "white"
  },

  tag: {
    color: "#38bdf8"
  },

  chatBox: {
    flex: 1,
    padding: "20px",
    overflowY: "auto",
    display: "flex",
    flexDirection: "column",
    gap: "12px"
  },

  placeholder: {
    textAlign: "center",
    color: "#64748b",
    marginTop: "120px"
  },

  userMsg: {
    alignSelf: "flex-end",
    background: "#2563eb",
    color: "white",
    padding: "12px 16px",
    borderRadius: "10px",
    maxWidth: "70%"
  },

  botMsg: {
    alignSelf: "flex-start",
    background: "#1e293b",
    color: "#e2e8f0",
    padding: "12px 16px",
    borderRadius: "10px",
    maxWidth: "70%"
  },

  loading: {
    color: "#38bdf8"
  },

  inputArea: {
    padding: "15px",
    borderTop: "1px solid #1e293b",
    display: "flex",
    gap: "10px"
  },

  input: {
    flex: 1,
    padding: "12px",
    borderRadius: "8px",
    border: "none",
    background: "#020617",
    color: "white"
  },

  button: {
    background: "#3b82f6",
    border: "none",
    color: "white",
    padding: "12px 20px",
    borderRadius: "8px",
    cursor: "pointer"
  }

};

export default App;