import { useState } from "react";
import { ChevronLeft, ChevronRight, Edit2, Trash2 } from "lucide-react";
import { useLocation, useNavigate } from "react-router";

const Topics = () => {
  // Sample data - replace with location.state?.topics in your app
  const location = useLocation();
  const backendTopics = location.state?.topics || [];

  const [topics, setTopics] = useState(
    backendTopics.map((topic, index) => ({
      id: `topic-${index}`,
      name: topic,
      confidence: undefined,
    }))
  );

  const [editingTopic, setEditingTopic] = useState(null);
  const [editValue, setEditValue] = useState("");
  const [hoveredRating, setHoveredRating] = useState(null);

  const labels = ["Very Weak", "Weak", "Moderate", "Strong", "Very Confident"];

  const handleEdit = (topic, index) => {
    setEditingTopic(index);
    setEditValue(topic.name);
  };

  const handleSave = () => {
    const newTopics = [...topics];
    newTopics[editingTopic] = { ...newTopics[editingTopic], name: editValue };
    setTopics(newTopics);
    setEditingTopic(null);
  };

  const handleDelete = () => {
    const newTopics = topics.filter((_, i) => i !== editingTopic);
    setTopics(newTopics);
    setEditingTopic(null);
  };

  const handleConfidenceSelect = (topicId, rating) => {
    setTopics((prev) =>
      prev.map((t) => (t.id === topicId ? { ...t, confidence: rating } : t))
    );
  };

  const [showConfirmModal, setShowConfirmModal] = useState(false);
  const unratedCount = topics.filter((t) => t.confidence === undefined).length;

  const handleGeneratePredictions = () => {
    if (unratedCount > 0) {
      setShowConfirmModal(true);
    } else {
      proceedToNextStage();
    }
  };

  const proceedToNextStage = () => {
    const finalTopics = topics.map((t) => ({
      ...t,
      confidence: t.confidence ?? 3,
    }));
    console.log("Topics with ratings:", finalTopics);
    // Navigate to next page with finalTopics data
    setShowConfirmModal(false);
  };

  return (
    <div style={{ minHeight: "100vh", backgroundColor: "#F8FAFC" }}>
      {/* Top Navigation Bar */}
      <div
        style={{
          background: "white",
          borderBottom: "1px solid #E2E8F0",
          padding: "16px 24px",
        }}
      >
        <div
          style={{
            maxWidth: "900px",
            margin: "0 auto",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
          }}
        >
          <div
            style={{
              fontSize: "20px",
              fontWeight: "600",
              color: "#2563EB",
              fontFamily: "'Inter', sans-serif",
            }}
          >
            ExamInsight
          </div>
          <div style={{ display: "flex", gap: "24px" }}>
            <span
              style={{
                color: "#64748B",
                cursor: "pointer",
                fontFamily: "'Inter', sans-serif",
              }}
            >
              About
            </span>
            <span
              style={{
                color: "#64748B",
                cursor: "pointer",
                fontFamily: "'Inter', sans-serif",
              }}
            >
              Login
            </span>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div
        style={{
          maxWidth: "900px",
          margin: "0 auto",
          padding: "40px 24px 140px",
        }}
      >
        {/* Header */}
        <div style={{ textAlign: "center", marginBottom: "48px" }}>
          <h1
            style={{
              fontFamily: "'Inter', sans-serif",
              fontSize: "32px",
              fontWeight: "600",
              color: "#1E293B",
              margin: "0 0 12px 0",
            }}
          >
            Review Topics & Rate Your Confidence
          </h1>
          <p
            style={{
              fontFamily: "'Inter', sans-serif",
              fontSize: "16px",
              color: "#64748B",
              margin: "0",
            }}
          >
            Edit topics as needed and rate your confidence level for each one
          </p>
        </div>

        {/* Topics List */}
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            gap: "16px",
          }}
        >
          {topics.map((topic, index) => (
            <div
              key={topic.id}
              style={{
                background: "white",
                borderRadius: "12px",
                padding: "24px",
                boxShadow: "0 1px 3px rgba(0, 0, 0, 0.1)",
                transition: "box-shadow 0.2s",
              }}
              onMouseEnter={(e) => {
                e.currentTarget.style.boxShadow =
                  "0 4px 12px rgba(0, 0, 0, 0.1)";
              }}
              onMouseLeave={(e) => {
                e.currentTarget.style.boxShadow =
                  "0 1px 3px rgba(0, 0, 0, 0.1)";
              }}
            >
              {/* Topic Name with Edit Button */}
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  marginBottom: "20px",
                }}
              >
                <div
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "12px",
                    flex: 1,
                  }}
                >
                  <span
                    style={{
                      fontFamily: "'Inter', sans-serif",
                      fontSize: "16px",
                      fontWeight: "500",
                      color: "#1E293B",
                    }}
                  >
                    {topic.name}
                  </span>
                  <Edit2
                    size={16}
                    style={{
                      color: "#64748B",
                      cursor: "pointer",
                      transition: "color 0.2s",
                    }}
                    onClick={() => handleEdit(topic, index)}
                    onMouseEnter={(e) =>
                      (e.currentTarget.style.color = "#2563EB")
                    }
                    onMouseLeave={(e) =>
                      (e.currentTarget.style.color = "#64748B")
                    }
                  />
                </div>
              </div>

              {/* Confidence Rating */}
              <div
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: "16px",
                }}
              >
                <span
                  style={{
                    fontFamily: "'Inter', sans-serif",
                    fontSize: "14px",
                    color: "#64748B",
                    minWidth: "120px",
                  }}
                >
                  Confidence Level:
                </span>
                <div
                  style={{
                    display: "flex",
                    gap: "12px",
                  }}
                >
                  {[1, 2, 3, 4, 5].map((rating) => (
                    <div
                      key={rating}
                      style={{ position: "relative" }}
                      onMouseEnter={() =>
                        setHoveredRating(`${topic.id}-${rating}`)
                      }
                      onMouseLeave={() => setHoveredRating(null)}
                    >
                      <div
                        onClick={() => handleConfidenceSelect(topic.id, rating)}
                        style={{
                          width: "44px",
                          height: "44px",
                          borderRadius: "50%",
                          border: `2px solid ${
                            topic.confidence === rating
                              ? "#2563EB"
                              : hoveredRating === `${topic.id}-${rating}`
                              ? "#2563EB"
                              : "#E2E8F0"
                          }`,
                          display: "flex",
                          alignItems: "center",
                          justifyContent: "center",
                          fontSize: "14px",
                          fontWeight: "600",
                          color:
                            topic.confidence === rating ? "white" : "#64748B",
                          cursor: "pointer",
                          transition: "all 0.2s",
                          fontFamily: "'Inter', sans-serif",
                          background:
                            topic.confidence === rating ? "#2563EB" : "white",
                          transform:
                            hoveredRating === `${topic.id}-${rating}`
                              ? "scale(1.1)"
                              : "scale(1)",
                        }}
                      >
                        {rating}
                      </div>
                      {hoveredRating === `${topic.id}-${rating}` && (
                        <div
                          style={{
                            position: "absolute",
                            bottom: "100%",
                            left: "50%",
                            transform: "translateX(-50%)",
                            marginBottom: "8px",
                            padding: "6px 12px",
                            background: "#1E293B",
                            color: "white",
                            fontSize: "12px",
                            borderRadius: "6px",
                            whiteSpace: "nowrap",
                            pointerEvents: "none",
                            fontFamily: "'Inter', sans-serif",
                            zIndex: 10,
                          }}
                        >
                          {labels[rating - 1]}
                          <div
                            style={{
                              position: "absolute",
                              top: "100%",
                              left: "50%",
                              transform: "translateX(-50%)",
                              border: "4px solid transparent",
                              borderTopColor: "#1E293B",
                            }}
                          />
                        </div>
                      )}
                    </div>
                  ))}
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Fixed Footer */}
      <div
        style={{
          position: "fixed",
          bottom: 0,
          left: 0,
          right: 0,
          background: "white",
          borderTop: "1px solid #E2E8F0",
          padding: "20px 24px",
          boxShadow: "0 -2px 10px rgba(0, 0, 0, 0.05)",
          zIndex: 100,
        }}
      >
        <div
          style={{
            maxWidth: "900px",
            margin: "0 auto",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
          }}
        >
          <button
            onClick={() => console.log("Go back")}
            style={{
              background: "white",
              color: "#64748B",
              border: "1px solid #E2E8F0",
              padding: "12px 24px",
              borderRadius: "8px",
              fontSize: "16px",
              fontWeight: "500",
              cursor: "pointer",
              transition: "all 0.2s",
              fontFamily: "'Inter', sans-serif",
              display: "flex",
              alignItems: "center",
              gap: "4px",
            }}
            onMouseEnter={(e) => {
              e.currentTarget.style.borderColor = "#CBD5E1";
              e.currentTarget.style.background = "#F8FAFC";
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.borderColor = "#E2E8F0";
              e.currentTarget.style.background = "white";
            }}
          >
            <ChevronLeft size={18} />
            Back
          </button>
          <button
            onClick={handleGeneratePredictions}
            style={{
              background: "#2563EB",
              color: "white",
              border: "none",
              padding: "12px 32px",
              borderRadius: "8px",
              fontSize: "16px",
              fontWeight: "500",
              cursor: "pointer",
              transition: "all 0.2s",
              fontFamily: "'Inter', sans-serif",
              display: "flex",
              alignItems: "center",
              gap: "4px",
            }}
            onMouseEnter={(e) => {
              e.currentTarget.style.background = "#1D4ED8";
              e.currentTarget.style.boxShadow =
                "0 4px 12px rgba(37, 99, 235, 0.3)";
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.background = "#2563EB";
              e.currentTarget.style.boxShadow = "none";
            }}
          >
            Generate Predictions
            <ChevronRight size={18} />
          </button>
        </div>
      </div>

      {/* Edit Modal */}
      {editingTopic !== null && (
        <div
          onClick={() => setEditingTopic(null)}
          style={{
            position: "fixed",
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            background: "rgba(0, 0, 0, 0.5)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            zIndex: 1000,
          }}
        >
          <div
            onClick={(e) => e.stopPropagation()}
            style={{
              background: "white",
              borderRadius: "12px",
              padding: "32px",
              width: "90%",
              maxWidth: "500px",
              boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.1)",
            }}
          >
            <h3
              style={{
                fontFamily: "'Inter', sans-serif",
                fontSize: "20px",
                fontWeight: "600",
                color: "#1E293B",
                margin: "0 0 20px 0",
              }}
            >
              Edit Topic
            </h3>
            <input
              type="text"
              value={editValue}
              onChange={(e) => setEditValue(e.target.value)}
              placeholder="Enter topic name"
              autoFocus
              style={{
                width: "100%",
                padding: "12px 16px",
                border: "1px solid #E2E8F0",
                borderRadius: "8px",
                fontSize: "16px",
                fontFamily: "'Inter', sans-serif",
                marginBottom: "24px",
                outline: "none",
                transition: "border-color 0.2s",
              }}
              onFocus={(e) => (e.currentTarget.style.borderColor = "#2563EB")}
              onBlur={(e) => (e.currentTarget.style.borderColor = "#E2E8F0")}
            />
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                gap: "12px",
              }}
            >
              <button
                onClick={handleDelete}
                style={{
                  background: "#EF4444",
                  color: "white",
                  border: "none",
                  padding: "10px 20px",
                  borderRadius: "8px",
                  fontSize: "14px",
                  fontWeight: "500",
                  cursor: "pointer",
                  transition: "background 0.2s",
                  fontFamily: "'Inter', sans-serif",
                  display: "flex",
                  alignItems: "center",
                  gap: "6px",
                }}
                onMouseEnter={(e) =>
                  (e.currentTarget.style.background = "#DC2626")
                }
                onMouseLeave={(e) =>
                  (e.currentTarget.style.background = "#EF4444")
                }
              >
                <Trash2 size={16} />
                Delete
              </button>
              <div style={{ display: "flex", gap: "12px" }}>
                <button
                  onClick={() => setEditingTopic(null)}
                  style={{
                    background: "white",
                    color: "#64748B",
                    border: "1px solid #E2E8F0",
                    padding: "10px 20px",
                    borderRadius: "8px",
                    fontSize: "14px",
                    fontWeight: "500",
                    cursor: "pointer",
                    transition: "all 0.2s",
                    fontFamily: "'Inter', sans-serif",
                  }}
                  onMouseEnter={(e) => {
                    e.currentTarget.style.borderColor = "#CBD5E1";
                    e.currentTarget.style.background = "#F8FAFC";
                  }}
                  onMouseLeave={(e) => {
                    e.currentTarget.style.borderColor = "#E2E8F0";
                    e.currentTarget.style.background = "white";
                  }}
                >
                  Cancel
                </button>
                <button
                  onClick={handleSave}
                  style={{
                    background: "#2563EB",
                    color: "white",
                    border: "none",
                    padding: "10px 24px",
                    borderRadius: "8px",
                    fontSize: "14px",
                    fontWeight: "500",
                    cursor: "pointer",
                    transition: "background 0.2s",
                    fontFamily: "'Inter', sans-serif",
                  }}
                  onMouseEnter={(e) =>
                    (e.currentTarget.style.background = "#1D4ED8")
                  }
                  onMouseLeave={(e) =>
                    (e.currentTarget.style.background = "#2563EB")
                  }
                >
                  Save
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Confirmation Modal */}
      {showConfirmModal && (
        <div
          onClick={() => setShowConfirmModal(false)}
          style={{
            position: "fixed",
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            background: "rgba(0, 0, 0, 0.5)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            zIndex: 1000,
          }}
        >
          <div
            onClick={(e) => e.stopPropagation()}
            style={{
              background: "white",
              borderRadius: "12px",
              padding: "32px",
              width: "90%",
              maxWidth: "480px",
              boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.1)",
            }}
          >
            <h3
              style={{
                fontFamily: "'Inter', sans-serif",
                fontSize: "20px",
                fontWeight: "600",
                color: "#1E293B",
                margin: "0 0 16px 0",
              }}
            >
              Confirm & Continue
            </h3>
            <p
              style={{
                fontFamily: "'Inter', sans-serif",
                fontSize: "15px",
                color: "#64748B",
                lineHeight: "1.6",
                margin: "0 0 24px 0",
              }}
            >
              You have{" "}
              <strong style={{ color: "#1E293B" }}>
                {unratedCount} topic{unratedCount > 1 ? "s" : ""}
              </strong>{" "}
              without a confidence rating.{" "}
              {unratedCount > 1 ? "These will" : "This will"} automatically
              default to{" "}
              <strong style={{ color: "#1E293B" }}>Moderate (3)</strong>.
            </p>
            <div
              style={{
                display: "flex",
                justifyContent: "flex-end",
                gap: "12px",
              }}
            >
              <button
                onClick={() => setShowConfirmModal(false)}
                style={{
                  background: "white",
                  color: "#64748B",
                  border: "1px solid #E2E8F0",
                  padding: "10px 20px",
                  borderRadius: "8px",
                  fontSize: "14px",
                  fontWeight: "500",
                  cursor: "pointer",
                  transition: "all 0.2s",
                  fontFamily: "'Inter', sans-serif",
                }}
                onMouseEnter={(e) => {
                  e.currentTarget.style.borderColor = "#CBD5E1";
                  e.currentTarget.style.background = "#F8FAFC";
                }}
                onMouseLeave={(e) => {
                  e.currentTarget.style.borderColor = "#E2E8F0";
                  e.currentTarget.style.background = "white";
                }}
              >
                Go Back
              </button>
              <button
                onClick={proceedToNextStage}
                style={{
                  background: "#2563EB",
                  color: "white",
                  border: "none",
                  padding: "10px 24px",
                  borderRadius: "8px",
                  fontSize: "14px",
                  fontWeight: "500",
                  cursor: "pointer",
                  transition: "background 0.2s",
                  fontFamily: "'Inter', sans-serif",
                }}
                onMouseEnter={(e) =>
                  (e.currentTarget.style.background = "#1D4ED8")
                }
                onMouseLeave={(e) =>
                  (e.currentTarget.style.background = "#2563EB")
                }
              >
                Continue
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Topics;
