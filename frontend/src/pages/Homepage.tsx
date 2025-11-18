import { useState } from "react";
import { useNavigate } from "react-router";
import { ChevronRight, FileText, Upload } from "lucide-react";
import styles from "./styles.module.css";
import Loading from "./Loading";

const Homepage = () => {
  const navigate = useNavigate();
  const [pastQuestionsFile, setPastQuestionsFile] = useState(null);
  const [slidesFile, setSlidesFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileUpload = (e, type) => {
    const file = e.target.files[0];
    if (file) {
      if (type === "questions") {
        setPastQuestionsFile(file);
      } else {
        setSlidesFile(file);
      }
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!slidesFile || !pastQuestionsFile) return;

    setLoading(true);

    const formData = new FormData();
    formData.append("slides", slidesFile);
    formData.append("exams", pastQuestionsFile);

    try {
      const res = await fetch("http://localhost:5000/analyze", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      console.log("Backend response:", data);

      if (data.success) {
        navigate("/insights", {
          state: { data: data },
        });
      } else {
        alert("Error: " + data.message);
      }
    } catch (error) {
      console.error(error);
      alert("Upload failed.");
    } finally {
      setLoading(false);
    }
  };

  const canContinue = pastQuestionsFile && slidesFile;

  if (loading) return <Loading />;

  return (
    <div className={styles.app}>
      <div className={styles.topBar}>
        <div className={styles.logo}>ExamInsight</div>
        <div className={styles.navLinks}>
          <span className={styles.navLink}>About</span>
          <span className={styles.navLink}>Login</span>
        </div>
      </div>

      <div className={styles.heroSection}>
        <h1 className={styles.title}>Prepare Smarter, and Harder</h1>
        <p className={styles.subtitle}>
          Upload your course materials and get a personalized exam-priority
          plan.
        </p>
        <form onSubmit={handleSubmit}>
          <div className={styles.uploadGrid}>
            <label htmlFor="questionsFile">
              <div
                className={`${styles.uploadCard} ${
                  pastQuestionsFile ? styles.uploadCardActive : ""
                }`}
              >
                <FileText className={styles.uploadIcon} />
                <div className={styles.uploadTitle}>Upload Past Questions</div>
                <div className={styles.uploadText}>
                  Upload 3–5 years past questions (PDF)
                </div>
                <div className={`${styles.button} ${styles.buttonSecondary}`}>
                  Choose File
                </div>
                {/* <div className={styles.uploadSubtext}>Or drag and drop</div> */}
                {pastQuestionsFile && (
                  <div className={styles.fileName}>
                    ✓ {pastQuestionsFile.name}
                  </div>
                )}
              </div>
              <input
                id="questionsFile"
                type="file"
                accept=".pdf"
                className={styles.fileInput}
                onChange={(e) => handleFileUpload(e, "questions")}
              />
            </label>

            <label htmlFor="slidesFile">
              <div
                className={`${styles.uploadCard} ${
                  slidesFile ? styles.uploadCardActive : ""
                }`}
              >
                <Upload className={styles.uploadIcon} />
                <div className={styles.uploadTitle}>Upload Lecture Slides</div>
                <div className={styles.uploadText}>
                  Upload lecture slides or syllabus (PDF)
                </div>
                <div className={`${styles.button} ${styles.buttonSecondary}`}>
                  Choose File
                </div>
                {/* <div className={styles.uploadSubtext}>Or drag and drop</div> */}
                {slidesFile && (
                  <div className={styles.fileName}>✓ {slidesFile.name}</div>
                )}
              </div>
              <input
                id="slidesFile"
                type="file"
                accept=".pdf"
                className={styles.fileInput}
                onChange={(e) => handleFileUpload(e, "slides")}
              />
            </label>
          </div>

          <button
            className={`${styles.button} ${
              canContinue ? styles.buttonPrimary : styles.buttonPrimaryDisabled
            } ${styles.continueButton}`}
            disabled={!canContinue}
            type="submit"
            onClick={handleSubmit}
          >
            Continue{" "}
            <ChevronRight
              size={18}
              style={{
                display: "inline",
                marginLeft: "4px",
                verticalAlign: "middle",
              }}
            />
          </button>
        </form>
      </div>
    </div>
  );
};

export default Homepage;
