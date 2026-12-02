
import { useState } from 'react'
import './App.css'

function App() {
  const [file, setFile] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function analyseResume() {
    if (!file || !jobDescription.trim()) {
      setError('Please upload a resume and enter a job description.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    const formData = new FormData()
    formData.append('file', file)
    formData.append('job_description', jobDescription)

    try {
      const response = await fetch(
        'http://127.0.0.1:8000/resume/analyze',
        {
          method: 'POST',
          body: formData
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Analysis failed.')
      }

      setResult(data)
    } catch (err) {
      setError(
        typeof err.message === 'string'
          ? err.message
          : 'Could not connect to the backend.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header className="navbar">
        <div className="brand">
          <span className="brand-icon">R</span>
          Resume<span>Optimiser</span>
        </div>
        <span className="nav-label">Resume analysis tool</span>
      </header>

      <main className="container">
        <section className="hero">
          <span className="eyebrow">YOUR CAREER, OPTIMISED</span>
          <h1>Make your resume work <span>smarter.</span></h1>
          <p>
            Compare your resume against a job description and discover
            where your skills stand.
          </p>
        </section>

        <section className="input-grid">
          <div className="panel">
            <h2>01. Upload your resume</h2>
            <p className="panel-description">
              Upload your resume in PDF format.
            </p>

            <label className="upload-area">
              <input
                type="file"
                accept=".pdf,application/pdf"
                onChange={(e) => {
                  setFile(e.target.files[0] || null)
                  setResult(null)
                  setError('')
                }}
              />
              <span className="upload-icon">↑</span>
              <strong>
                {file ? file.name : 'Choose your resume'}
              </strong>
              <span>
                {file ? 'PDF selected' : 'Click here to browse PDF files'}
              </span>
            </label>
          </div>

          <div className="panel">
            <h2>02. Add job description</h2>
            <p className="panel-description">
              Paste the job requirements below.
            </p>

            <textarea
              value={jobDescription}
              onChange={(e) => {
                setJobDescription(e.target.value)
                setResult(null)
                setError('')
              }}
              placeholder={'Software Engineer Intern\n\nRequired skills:\nPython, Java, SQL, Docker, Git\n\nPreferred skills:\nReact, AWS'}
            />
          </div>
        </section>

        <button
          className="analyse-button"
          onClick={analyseResume}
          disabled={loading}
        >
          {loading ? 'Analysing your resume...' : 'Analyse my resume →'}
        </button>

        {error && <div className="error-message">{error}</div>}

        {result && (
          <section className="results">
            <div className="results-heading">
              <span className="eyebrow">YOUR RESULTS</span>
              <h2>Resume analysis</h2>
            </div>

            <div className="score-card">
              <div>
                <p>Required skills match</p>
                <strong>
                  {Math.round(result.skillAnalysis.score)}%
                </strong>
              </div>
              <p>
                Based on the required skills detected in the job description.
              </p>
            </div>

            <div className="result-grid">
              <div className="result-card">
                <h3>Matched required skills</h3>
                {result.skillAnalysis.required.matched_skills.map(skill => (
                  <span className="skill matched" key={skill}>
                    ✓ {skill}
                  </span>
                ))}
              </div>

              <div className="result-card">
                <h3>Missing required skills</h3>
                {result.skillAnalysis.required.missing_skills.map(skill => (
                  <span className="skill missing" key={skill}>
                    + {skill}
                  </span>
                ))}
              </div>

              <div className="result-card">
                <h3>Preferred skills</h3>
                {result.skillAnalysis.preferred.matched_skills.map(skill => (
                  <span className="skill matched" key={skill}>
                    ✓ {skill}
                  </span>
                ))}
                {result.skillAnalysis.preferred.missing_skills.map(skill => (
                  <span className="skill missing" key={skill}>
                    + {skill}
                  </span>
                ))}
              </div>

              <div className="result-card">
                <h3>Detected technologies</h3>
                {result.detectedTechnologies.map(tech => (
                  <span className="skill technology" key={tech}>
                    {tech}
                  </span>
                ))}
              </div>
            </div>

            <div className="result-card gaps-card">
              <h3>Skill gaps to work on</h3>
              {result.gaps.length === 0
                ? <p>No skill gaps detected!</p>
                : result.gaps.map((gap, index) => (
                    <p key={index}>{gap.message}</p>
                  ))
              }
            </div>
          </section>
        )}
      </main>

      <footer>
        Resume Optimiser · Built with React and FastAPI
      </footer>
    </div>
  )
}

export default App
