import { useState, useEffect } from "react";
import { Brain, Sparkles, Zap } from "lucide-react";
import styles from "./styles.module.css";

const funMessages = [
  "🎯 Shredding your uploads into tiny, processable data confetti...",
  "🤖 Teaching our AI to read faster than a caffeinated college student...",
  "📚 Extracting topics with surgical precision...",
  "🔍 Applying our state-of-the-art sarcasm detector... just kidding!",
  "🌡️ Our servers are currently generating enough heat to toast 50 slices of bread...",
  "🎨 Painting your academic landscape with topic brushstrokes...",
  "🧠 Neurons firing. Synapses connecting. Topics emerging...",
  "⚡ Channeling the collective wisdom of past exam papers...",
  "🎭 Giving each topic a dramatic entrance...",
  "🎪 Juggling PDFs while riding a unicycle (digitally)...",
  "🚀 Launching topic extraction missiles...",
  "🎼 Rendering the final report with a dramatic orchestral score...",
];

const Loading = () => {
  const [progress, setProgress] = useState(0);
  const [currentMessage, setCurrentMessage] = useState(0);
  useEffect(() => {
    // Rotate through fun messages
    const messageInterval = setInterval(() => {
      setCurrentMessage((prev) => (prev + 1) % funMessages.length);
    }, 3000);

    // Simulate progress
    const progressInterval = setInterval(() => {
      setProgress((prev) => {
        if (prev >= 95) return prev;
        return prev + Math.random() * 10;
      });
    }, 500);

    return () => {
      clearInterval(messageInterval);
      clearInterval(progressInterval);
    };
  }, []);

  // Simulate progress

  return (
    <div className={styles.app}>
      <div className={styles.topBar}>
        <div className={styles.logo}>ExamInsight</div>
        <div className={styles.navLinks}>
          <span className={styles.navLink}>About</span>
          <span className={styles.navLink}>Login</span>
        </div>
      </div>

      <div className={styles.container}>
        <div
          style={{
            maxWidth: "600px",
            margin: "0 auto",
            textAlign: "center",
            padding: "60px 20px",
          }}
        >
          {/* Animated Icon */}
          <div
            style={{
              marginBottom: "40px",
              display: "flex",
              justifyContent: "center",
              gap: "20px",
            }}
          >
            <Brain
              size={48}
              style={{
                color: "#6366f1",
                animation: "pulse 2s ease-in-out infinite",
              }}
            />
            <Sparkles
              size={48}
              style={{
                color: "#ec4899",
                animation: "pulse 2s ease-in-out infinite 0.3s",
              }}
            />
            <Zap
              size={48}
              style={{
                color: "#f59e0b",
                animation: "pulse 2s ease-in-out infinite 0.6s",
              }}
            />
          </div>

          <h1
            style={{
              fontSize: "32px",
              fontWeight: "700",
              color: "#1f2937",
              marginBottom: "16px",
            }}
          >
            Processing Your Documents
          </h1>

          <p
            style={{
              fontSize: "18px",
              color: "#6b7280",
              marginBottom: "40px",
              minHeight: "60px",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              transition: "opacity 0.3s",
            }}
          >
            {funMessages[currentMessage]}
          </p>

          {/* Progress Bar */}
          <div
            style={{
              width: "100%",
              height: "8px",
              backgroundColor: "#e5e7eb",
              borderRadius: "9999px",
              overflow: "hidden",
              marginBottom: "16px",
            }}
          >
            <div
              style={{
                height: "100%",
                background: "linear-gradient(90deg, #6366f1, #ec4899, #f59e0b)",
                borderRadius: "9999px",
                transition: "width 0.5s ease-out",
                width: `${progress}%`,
              }}
            />
          </div>

          <p
            style={{
              fontSize: "14px",
              color: "#9ca3af",
            }}
          >
            {Math.round(progress)}% complete
          </p>

          {/* Floating Dots Animation */}
          <div
            style={{
              marginTop: "60px",
              display: "flex",
              justifyContent: "center",
              gap: "12px",
            }}
          >
            {[0, 1, 2].map((i) => (
              <div
                key={i}
                style={{
                  width: "12px",
                  height: "12px",
                  backgroundColor: "#6366f1",
                  borderRadius: "50%",
                  animation: `bounce 1.4s ease-in-out infinite ${i * 0.2}s`,
                }}
              />
            ))}
          </div>

          <style>{`
              @keyframes pulse {
                0%, 100% {
                  opacity: 1;
                  transform: scale(1);
                }
                50% {
                  opacity: 0.5;
                  transform: scale(1.1);
                }
              }

              @keyframes bounce {
                0%, 80%, 100% {
                  transform: translateY(0);
                }
                40% {
                  transform: translateY(-20px);
                }
              }
            `}</style>
        </div>
      </div>
    </div>
  );
};

export default Loading;
