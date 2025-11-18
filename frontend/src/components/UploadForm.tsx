import { FileText, Upload, ChevronRight, AlertCircle } from "lucide-react";
import { useState } from "react";

const UploadForm = ({ onUploadComplete, styles }) => {
  const [pastQuestionsFile, setPastQuestionsFile] = useState(null);
  const [slidesFile, setSlidesFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileUpload = (e, type) => {
    const file = e.target.files[0];
    if (file && file.type === "application/pdf") {
      if (type === "questions") {
        setPastQuestionsFile(file);
      } else {
        setSlidesFile(file);
      }
      setError(null);
    } else {
      setError("Please upload a valid PDF file");
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!pastQuestionsFile || !slidesFile) {
      setError("Please upload both files");
      return;
    }

    setUploading(true);
    setError(null);

    try {
      // First upload slides to extract topics
      const slidesFormData = new FormData();
      slidesFormData.append("file", slidesFile);

      const slidesResponse = await fetch(
        "http://localhost:5000/upload/slides",
        {
          method: "POST",
          body: slidesFormData,
        }
      );

      if (!slidesResponse.ok) {
        throw new Error("Failed to process slides");
      }

      const slidesData = await slidesResponse.json();

      // Then upload exam papers
      const examsFormData = new FormData();
      examsFormData.append("files", pastQuestionsFile);

      const examsResponse = await fetch("http://localhost:5000/upload/exams", {
        method: "POST",
        body: examsFormData,
      });

      if (!examsResponse.ok) {
        throw new Error("Failed to process exam papers");
      }

      const examsData = await examsResponse.json();

      // Call the completion handler with the extracted data
      onUploadComplete({
        topics: slidesData.topics || [],
        questions: examsData.questions || [],
      });
    } catch (err) {
      console.error("Upload error:", err);
      setError(err.message || "Failed to process files. Please try again.");
      setUploading(false);
    }
  };

  const canContinue = pastQuestionsFile && slidesFile && !uploading;

  return (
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
            <div className={styles.uploadSubtext}>Or drag and drop</div>
            {pastQuestionsFile && (
              <div className={styles.fileName}>✓ {pastQuestionsFile.name}</div>
            )}
          </div>
          <input
            id="questionsFile"
            type="file"
            accept=".pdf"
            className={styles.fileInput}
            onChange={(e) => handleFileUpload(e, "questions")}
            disabled={uploading}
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
            <div className={styles.uploadSubtext}>Or drag and drop</div>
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
            disabled={uploading}
          />
        </label>
      </div>

      {error && (
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: "8px",
            padding: "12px",
            backgroundColor: "#fee",
            border: "1px solid #fcc",
            borderRadius: "8px",
            marginTop: "16px",
            color: "#c00",
          }}
        >
          <AlertCircle size={20} />
          <span>{error}</span>
        </div>
      )}

      <button
        className={`${styles.button} ${
          canContinue ? styles.buttonPrimary : styles.buttonPrimaryDisabled
        } ${styles.continueButton}`}
        disabled={!canContinue}
        type="submit"
      >
        {uploading ? "Processing..." : "Continue"}{" "}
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
  );
};

export default UploadForm;
