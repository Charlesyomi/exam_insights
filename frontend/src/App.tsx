import { BrowserRouter, Route, Routes } from "react-router";
import "./App.css";
import Homepage from "./pages/Homepage";

import Topics from "./pages/Topics";
import ExamInsightDashboard from "./pages/ExamInsightDashboard";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Homepage />} />
        <Route path="/topics" element={<Topics />} />
        <Route path="/insights" element={<ExamInsightDashboard />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
