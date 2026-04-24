import { useState, useRef, useEffect } from "react";
import axios from "axios";
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { FaPaperPlane, FaUser } from "react-icons/fa";
import { BsStars } from "react-icons/bs";
import styles from "./Chat.module.css";

function Dashboard() {
    const [messages, setMessages] = useState([
        { id: 1, text: "Hello! I'm your Spotify Agent. How can I help you with your music today?", sender: "bot" }
    ]);
    const [input, setInput] = useState("");
    const messagesContainerRef = useRef(null);

    const [isLoading, setIsLoading] = useState(false);

    const scrollToBottom = () => {
        if (messagesContainerRef.current) {
            const { scrollHeight, clientHeight } = messagesContainerRef.current;
            messagesContainerRef.current.scrollTop = scrollHeight - clientHeight;
        }
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages, isLoading]);

    const handleSend = async () => {
        if (!input.trim() || isLoading) return;

        const userMsg = { id: Date.now(), text: input, sender: "user" };
        setMessages(prev => [...prev, userMsg]);
        setInput("");
        setIsLoading(true);

        try {
            const response = await axios.post(`${import.meta.env.VITE_APP_API_URI}/chat`, {
                message: input
            });

            if (response.data.status === 1) {
                const botMsg = { id: Date.now() + 1, text: response.data.data.response, sender: "bot" };
                setMessages(prev => [...prev, botMsg]);
            } else {
                console.error("Error from backend:", response.data.message);
            }
        } catch (error) {
            console.error("Error sending message:", error);
            const errorMsg = { id: Date.now() + 1, text: "Sorry, something went wrong. Please try again.", sender: "bot" };
            setMessages(prev => [...prev, errorMsg]);
        } finally {
            setIsLoading(false);
        }
    };

    const handleKeyDown = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSend();
        }
    };

    return (
        <div className={styles.chatContainer}>
            <div className={styles.messages} ref={messagesContainerRef}>
                {messages.map((msg) => (
                    <div key={msg.id} className={`${styles.message} ${msg.sender === 'user' ? styles.userMessage : styles.botMessage}`}>
                        <div className={styles.avatar}>
                            {msg.sender === 'user' ? null : <BsStars />}
                        </div>
                        <div className={styles.bubble}>
                            <ReactMarkdown remarkPlugins={[remarkGfm]}>
                                {msg.text}
                            </ReactMarkdown>
                        </div>
                    </div>
                ))}
                {isLoading && (
                    <div className={styles.loadingIndicator}>
                        <div className={styles.dot}></div>
                        <div className={styles.dot}></div>
                        <div className={styles.dot}></div>
                    </div>
                )}
            </div>

            <div className={styles.inputArea}>
                <div className={styles.inputWrapper}>
                    <input
                        className={styles.input}
                        placeholder="Ask about your playlists..."
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        onKeyDown={handleKeyDown}
                        disabled={isLoading}
                    />
                    <button
                        className={styles.sendButton}
                        onClick={handleSend}
                        disabled={!input.trim() || isLoading}
                    >
                        <FaPaperPlane />
                    </button>
                </div>
            </div>
        </div>
    );
}

export default Dashboard;
