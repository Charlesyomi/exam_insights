import { useState } from "react";
import {
  Download,
  Edit2,
  RefreshCw,
  TrendingUp,
  Clock,
  Target,
  AlertCircle,
  BookOpen,
} from "lucide-react";
import { useLocation } from "react-router";

// Mock data based on the provided JSON

const ExamInsightDashboard = () => {
  const location = useLocation();
  const [sortBy, setSortBy] = useState("priority");
  const data = location.state?.data || [];
  const studyPlan = data.study_plan;

  // Combine all priorities for sorting
  const allTopics = [
    ...studyPlan.high_priority,
    ...studyPlan.medium_priority,
    ...studyPlan.low_priority,
  ];

  // Sort topics based on selected criteria
  const sortedTopics = [...allTopics].sort((a, b) => {
    switch (sortBy) {
      case "probability":
        return b.appearance_probability - a.appearance_probability;
      case "weakness":
        return a.confidence - b.confidence;
      case "time":
        return b.study_time_hours - a.study_time_hours;
      default:
        return a.rank - b.rank;
    }
  });

  const getPriorityBadgeColor = (rank) => {
    if (rank <= 3) return "badge-critical";
    if (rank <= 10) return "badge-high";
    return "badge-low";
  };

  const getConfidenceColor = (confidence) => {
    if (confidence <= 2) return "#F59E0B";
    if (confidence <= 3) return "#3B82F6";
    return "#10B981";
  };

  const formatQuestionType = (type) => {
    const typeMap = {
      essay: "Essay Question",
      numerical: "Numerical Problem",
      derivation: "Derivation",
      mcq: "Multiple Choice",
    };
    return typeMap[type] || type;
  };

  const cleanTopicName = (topic) => {
    return topic.replace(/^\(cid:127\)\s*/, "").replace(/^•\s*/, "");
  };

  const handleDownloadPDF = () => {
    alert("PDF download functionality would be implemented here");
  };

  const handleEditConfidence = () => {
    alert("Navigate back to confidence rating screen");
  };

  const handleStartOver = () => {
    alert("Reset and start new analysis");
  };

  return (
    <div style={styles.container}>
      {/* Header Section */}
      <header style={styles.header}>
        <div style={styles.headerContent}>
          <div>
            <h1 style={styles.title}>Your Smart Study Priorities</h1>
            <p style={styles.subtitle}>
              Based on past questions, your confidence, and predicted exam
              trends
            </p>
          </div>

          {/* Sort Filter */}
          <div style={styles.filterContainer}>
            <label style={styles.filterLabel}>Sort by:</label>
            <select
              style={styles.select}
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
            >
              <option value="priority">Priority</option>
              <option value="probability">Probability</option>
              <option value="weakness">Weakness</option>
              <option value="time">Time Required</option>
            </select>
          </div>
        </div>

        {/* Summary Stats */}
        <div style={styles.statsGrid}>
          <div style={styles.statCard}>
            <Target size={24} color="#2563EB" />
            <div style={styles.statContent}>
              <div style={styles.statValue}>{studyPlan.total_topics}</div>
              <div style={styles.statLabel}>Total Topics</div>
            </div>
          </div>
          <div style={styles.statCard}>
            <Clock size={24} color="#F59E0B" />
            <div style={styles.statContent}>
              <div style={styles.statValue}>
                {studyPlan.total_recommended_hours}h
              </div>
              <div style={styles.statLabel}>Recommended Study Time</div>
            </div>
          </div>
          <div style={styles.statCard}>
            <AlertCircle size={24} color="#EF4444" />
            <div style={styles.statContent}>
              <div style={styles.statValue}>
                {studyPlan.summary.high_priority_count}
              </div>
              <div style={styles.statLabel}>High Priority Topics</div>
            </div>
          </div>
          <div style={styles.statCard}>
            <BookOpen size={24} color="#10B981" />
            <div style={styles.statContent}>
              <div style={styles.statValue}>
                {studyPlan.summary.avg_confidence}/5
              </div>
              <div style={styles.statLabel}>Avg Confidence</div>
            </div>
          </div>
        </div>

        {/* Critical Recommendations */}
        {studyPlan.recommendations.map((rec, idx) => (
          <div key={idx} style={styles.criticalAlert}>
            <AlertCircle size={20} color="#F59E0B" />
            <p style={styles.alertText}>{rec.message}</p>
          </div>
        ))}
      </header>

      {/* Priority List */}
      <main style={styles.main}>
        <div style={styles.topicList}>
          {sortedTopics.map((topic, index) => (
            <div key={index} style={styles.topicCard}>
              {/* Topic Header */}
              <div style={styles.topicHeader}>
                <h3 style={styles.topicTitle}>{cleanTopicName(topic.topic)}</h3>
                <span
                  style={{
                    ...styles.badge,
                    ...styles[getPriorityBadgeColor(topic.rank)],
                  }}
                >
                  #{topic.rank}
                </span>
              </div>

              {/* Probability Section */}
              <div style={styles.metricRow}>
                <div style={styles.metricItem}>
                  <TrendingUp size={16} color="#2563EB" />
                  <span style={styles.metricLabel}>
                    Exam Appearance Probability
                  </span>
                </div>
                <span style={styles.metricValue}>
                  {topic.appearance_probability}%
                </span>
              </div>
              <div style={styles.progressBar}>
                <div
                  style={{
                    ...styles.progressFill,
                    width: `${topic.appearance_probability}%`,
                  }}
                />
              </div>

              {/* Question Type */}
              <div style={styles.questionTypeTag}>
                <span style={styles.tagIcon}>📝</span>
                <span style={styles.tagText}>
                  Expected: {formatQuestionType(topic.predicted_question_type)}(
                  {Math.round(topic.avg_marks)} marks)
                </span>
              </div>

              {/* Confidence Section */}
              <div style={styles.confidenceSection}>
                <div style={styles.confidenceHeader}>
                  <span style={styles.confidenceLabel}>Your Confidence</span>
                  <span style={styles.confidenceValue}>
                    {topic.confidence}/5
                  </span>
                </div>
                <div style={styles.confidenceBar}>
                  <div
                    style={{
                      ...styles.confidenceFill,
                      width: `${(topic.confidence / 5) * 100}%`,
                      backgroundColor: getConfidenceColor(topic.confidence),
                    }}
                  />
                </div>
              </div>

              {/* Recommended Time */}
              <div style={styles.timeSection}>
                <Clock size={16} color="#64748B" />
                <span style={styles.timeText}>
                  Recommended Time:{" "}
                  <strong>{topic.study_time_hours} hours</strong>
                </span>
              </div>

              {/* Why This Matters */}
              <div style={styles.reasonSection}>
                <p style={styles.reasonText}>
                  {topic.appearance_probability > 75 && topic.confidence <= 3
                    ? `High exam probability (${topic.appearance_probability}%) + low confidence + requires ${topic.predicted_question_type}.`
                    : topic.appearance_probability > 75
                    ? `Very high exam probability (${topic.appearance_probability}%). Strong preparation recommended.`
                    : topic.confidence <= 2
                    ? `Identified weakness area. Building confidence here could significantly improve your score.`
                    : `Moderate priority. Review based on available time.`}
                </p>
              </div>
            </div>
          ))}
        </div>
      </main>

      {/* Action Footer */}
      <footer style={styles.footer}>
        <div style={styles.footerContent}>
          <button style={styles.textButton} onClick={handleStartOver}>
            <RefreshCw size={16} />
            Start Over
          </button>
          <div style={styles.footerActions}>
            <button
              style={styles.secondaryButton}
              onClick={handleEditConfidence}
            >
              <Edit2 size={16} />
              Edit Confidence Scores
            </button>
            <button style={styles.primaryButton} onClick={handleDownloadPDF}>
              <Download size={16} />
              Download Study Plan (PDF)
            </button>
          </div>
        </div>
      </footer>
    </div>
  );
};

const styles = {
  container: {
    minHeight: "100vh",
    backgroundColor: "#F8FAFC",
    fontFamily:
      'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
  },
  header: {
    backgroundColor: "#FFFFFF",
    padding: "32px 24px",
    borderBottom: "1px solid #E2E8F0",
  },
  headerContent: {
    maxWidth: "1200px",
    margin: "0 auto 32px",
    display: "flex",
    justifyContent: "space-between",
    alignItems: "flex-start",
    flexWrap: "wrap",
    gap: "16px",
  },
  title: {
    fontSize: "32px",
    fontWeight: "600",
    color: "#1E293B",
    margin: "0 0 8px 0",
  },
  subtitle: {
    fontSize: "16px",
    color: "#64748B",
    margin: 0,
  },
  filterContainer: {
    display: "flex",
    alignItems: "center",
    gap: "12px",
  },
  filterLabel: {
    fontSize: "14px",
    color: "#64748B",
    fontWeight: "500",
  },
  select: {
    padding: "8px 16px",
    fontSize: "14px",
    border: "1px solid #E2E8F0",
    borderRadius: "6px",
    backgroundColor: "#FFFFFF",
    color: "#1E293B",
    cursor: "pointer",
    outline: "none",
  },
  statsGrid: {
    maxWidth: "1200px",
    margin: "0 auto 24px",
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(240px, 1fr))",
    gap: "16px",
  },
  statCard: {
    display: "flex",
    alignItems: "center",
    gap: "16px",
    padding: "20px",
    backgroundColor: "#F8FAFC",
    borderRadius: "12px",
    border: "1px solid #E2E8F0",
  },
  statContent: {
    display: "flex",
    flexDirection: "column",
  },
  statValue: {
    fontSize: "24px",
    fontWeight: "600",
    color: "#1E293B",
  },
  statLabel: {
    fontSize: "12px",
    color: "#64748B",
    marginTop: "4px",
  },
  criticalAlert: {
    maxWidth: "1200px",
    margin: "0 auto",
    display: "flex",
    alignItems: "flex-start",
    gap: "12px",
    padding: "16px",
    backgroundColor: "#FEF3C7",
    border: "1px solid #FCD34D",
    borderRadius: "8px",
  },
  alertText: {
    fontSize: "14px",
    color: "#92400E",
    margin: 0,
    lineHeight: "1.5",
  },
  main: {
    maxWidth: "1200px",
    margin: "0 auto",
    padding: "32px 24px 120px",
  },
  topicList: {
    display: "flex",
    flexDirection: "column",
    gap: "16px",
  },
  topicCard: {
    backgroundColor: "#FFFFFF",
    borderRadius: "12px",
    padding: "24px",
    boxShadow: "0 1px 3px rgba(0, 0, 0, 0.1)",
    transition: "box-shadow 0.2s ease",
  },
  topicHeader: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "flex-start",
    marginBottom: "16px",
    gap: "16px",
  },
  topicTitle: {
    fontSize: "18px",
    fontWeight: "600",
    color: "#1E293B",
    margin: 0,
    flex: 1,
  },
  badge: {
    padding: "4px 12px",
    borderRadius: "12px",
    fontSize: "14px",
    fontWeight: "600",
    flexShrink: 0,
  },
  "badge-critical": {
    backgroundColor: "#FEF3C7",
    color: "#92400E",
    border: "1px solid #FCD34D",
  },
  "badge-high": {
    backgroundColor: "#DBEAFE",
    color: "#1E40AF",
    border: "1px solid #93C5FD",
  },
  "badge-low": {
    backgroundColor: "#F1F5F9",
    color: "#475569",
    border: "1px solid #CBD5E1",
  },
  metricRow: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "8px",
  },
  metricItem: {
    display: "flex",
    alignItems: "center",
    gap: "8px",
  },
  metricLabel: {
    fontSize: "14px",
    color: "#64748B",
    fontWeight: "500",
  },
  metricValue: {
    fontSize: "16px",
    fontWeight: "600",
    color: "#2563EB",
  },
  progressBar: {
    width: "100%",
    height: "8px",
    backgroundColor: "#E2E8F0",
    borderRadius: "4px",
    overflow: "hidden",
    marginBottom: "16px",
  },
  progressFill: {
    height: "100%",
    backgroundColor: "#2563EB",
    transition: "width 0.3s ease",
  },
  questionTypeTag: {
    display: "inline-flex",
    alignItems: "center",
    gap: "8px",
    padding: "8px 16px",
    backgroundColor: "#F8FAFC",
    borderRadius: "20px",
    marginBottom: "16px",
  },
  tagIcon: {
    fontSize: "16px",
  },
  tagText: {
    fontSize: "14px",
    color: "#475569",
  },
  confidenceSection: {
    marginBottom: "16px",
  },
  confidenceHeader: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "8px",
  },
  confidenceLabel: {
    fontSize: "14px",
    color: "#64748B",
    fontWeight: "500",
  },
  confidenceValue: {
    fontSize: "14px",
    fontWeight: "600",
    color: "#1E293B",
  },
  confidenceBar: {
    width: "100%",
    height: "6px",
    backgroundColor: "#E2E8F0",
    borderRadius: "3px",
    overflow: "hidden",
  },
  confidenceFill: {
    height: "100%",
    transition: "width 0.3s ease",
  },
  timeSection: {
    display: "flex",
    alignItems: "center",
    gap: "8px",
    padding: "12px 0",
    borderTop: "1px solid #F1F5F9",
    borderBottom: "1px solid #F1F5F9",
    marginBottom: "16px",
  },
  timeText: {
    fontSize: "14px",
    color: "#64748B",
  },
  reasonSection: {
    padding: "12px",
    backgroundColor: "#F8FAFC",
    borderRadius: "8px",
    borderLeft: "3px solid #2563EB",
  },
  reasonText: {
    fontSize: "13px",
    color: "#475569",
    margin: 0,
    lineHeight: "1.6",
  },
  footer: {
    position: "fixed",
    bottom: 0,
    left: 0,
    right: 0,
    backgroundColor: "#FFFFFF",
    borderTop: "1px solid #E2E8F0",
    padding: "20px 24px",
    boxShadow: "0 -2px 8px rgba(0, 0, 0, 0.05)",
  },
  footerContent: {
    maxWidth: "1200px",
    margin: "0 auto",
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    flexWrap: "wrap",
    gap: "16px",
  },
  footerActions: {
    display: "flex",
    gap: "12px",
    flexWrap: "wrap",
  },
  primaryButton: {
    display: "flex",
    alignItems: "center",
    gap: "8px",
    padding: "12px 24px",
    backgroundColor: "#2563EB",
    color: "#FFFFFF",
    border: "none",
    borderRadius: "8px",
    fontSize: "14px",
    fontWeight: "500",
    cursor: "pointer",
    transition: "all 0.2s ease",
  },
  secondaryButton: {
    display: "flex",
    alignItems: "center",
    gap: "8px",
    padding: "12px 24px",
    backgroundColor: "#FFFFFF",
    color: "#1E293B",
    border: "1px solid #E2E8F0",
    borderRadius: "8px",
    fontSize: "14px",
    fontWeight: "500",
    cursor: "pointer",
    transition: "all 0.2s ease",
  },
  textButton: {
    display: "flex",
    alignItems: "center",
    gap: "8px",
    padding: "8px 16px",
    backgroundColor: "transparent",
    color: "#64748B",
    border: "none",
    fontSize: "14px",
    cursor: "pointer",
    transition: "color 0.2s ease",
  },
};

export default ExamInsightDashboard;
