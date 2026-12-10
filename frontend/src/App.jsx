
import { useState } from 'react'
import './App.css'

function App() {
  const [file, setFile] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [downloading, setDownloading] = useState(false)
  const [error, setError] = useState('')

  async function analyseResume() {
    if (!file || !jobDescription.trim()) {
      setError('Please upload your resume and paste the job description before continuing.')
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
        throw new Error(data.detail || 'We could not complete the analysis. Please try again.')
      }

      setResult(data)

    } catch (err) {
      setError(
        err instanceof Error && typeof err.message === 'string'
          ? err.message
          : 'Could not connect to the backend. Please check that it is running.'
      )

    } finally {
      setLoading(false)
    }
  }

  async function downloadTailoredResume() {
    if (!file || !jobDescription.trim()) {
      setError('Please upload your resume and paste the job description first.')
      return
    }

    setDownloading(true)
    setError('')

    const formData = new FormData()
    formData.append('file', file)
    formData.append('job_description', jobDescription)

    try {
      const response = await fetch(
        'http://127.0.0.1:8000/resume/rewrite',
        {
          method: 'POST',
          body: formData
        }
      )

      if (!response.ok) {
        const data = await response.json()
        throw new Error(data.detail || 'Could not generate your resume.')
      }

      // Receive the generated Word document
      const blob = await response.blob()

      // Create a temporary download link
      const downloadUrl = window.URL.createObjectURL(blob)

      const link = document.createElement('a')
      link.href = downloadUrl
      link.download = 'tailored_resume.docx'

      document.body.appendChild(link)
      link.click()

      // Clean up the temporary link
      document.body.removeChild(link)
      window.URL.revokeObjectURL(downloadUrl)

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Something went wrong while generating your resume.'
      )

    } finally {
      setDownloading(false)
    }
  }

  return (
    <div className="app">
      <header className="navbar">
        <a className="brand" href="/">
          Resume Optimiser<span></span>
        </a>

        <span className="nav-label">
        </span>
      </header>

      <main className="container">
        <section className="hero">
          <p className="eyebrow">MAKING JOB APPLICATIONS A LITTLE EASIER</p>

          <h1>
            Finding a job is hard enough. Your resume shouldn't make it harder.
          </h1>

          <p className="hero-description">
            Tailoring your resume for every application can be time-consuming.
            I started building Resume Optimiser to make that process a little
            easier. Compare your resume with a job description, understand
            which skills align and identify areas you could improve before
            applying.
          </p>
        </section>

        <section className="review-form">
          <div className="form-introduction">
            <h2>Let's get started.</h2>

            <p>
              Upload your current resume and share the job description
              you're interested in. I'll compare the two and put together
              a breakdown of how your experience aligns with the role.
            </p>
          </div>

          <div className="form-section">
            <div className="section-heading">
              <span className="section-number">01</span>

              <div>
                <h2>Your resume</h2>
                <p>Choose the PDF or Word document you'd like to review.</p>
              </div>
            </div>

            <label className="upload-area">
              <input
                type="file"
                accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                onChange={(e) => {
                  setFile(e.target.files[0] || null)
                  setResult(null)
                  setError('')
                }}
              />

              <span className="upload-symbol">↑</span>

              <span className="upload-content">
                <strong>
                  {file ? file.name : 'Choose a file'}
                </strong>

                <span>
                  {file
                    ? 'Your resume is ready to review.'
                    : 'Select a PDF or Word document from your computer.'}
                </span>
              </span>

              <span className="browse-label">Browse</span>
            </label>
          </div>

          <div className="form-section job-section">
            <div className="section-heading">
              <span className="section-number">02</span>

              <div>
                <h2>The job description</h2>
                <p>Paste the description of the position you're applying for.</p>
              </div>
            </div>

            <textarea
              value={jobDescription}
              onChange={(e) => {
                setJobDescription(e.target.value)
                setResult(null)
                setError('')
              }}
              placeholder="Paste the job description here..."
            />
          </div>

          {error && (
            <div className="error-message">
              {error}
            </div>
          )}

          <div className="form-actions">
            <button
              className="analyse-button"
              onClick={analyseResume}
              disabled={loading || downloading}
            >
              {loading ? 'Comparing your resume...' : 'Compare my resume'}

              {!loading && <span>→</span>}
            </button>

            <p>
              The comparison is based on the resume and job description you provide.
            </p>
          </div>
        </section>

        {result && (
          <section className="results">

            <div className="results-intro">
              <p className="eyebrow">YOUR RESULTS</p>

              <h2>Your resume comparison</h2>

              <p>
                Here's a breakdown of how the skills in your resume
                compare with the requirements of the role.
              </p>
            </div>

            <div className="score-section">
              <div className="score-number">
                <strong>
                  {Math.round(result.skillAnalysis.score)}%
                </strong>

                <span>Match with required skills</span>
              </div>

              <div className="score-explanation">
                <h3>Understanding your results</h3>

                <p>
                  This percentage represents the required skills identified
                  in both your resume and the job description. It is intended
                  as a guide to help you review your application, rather than
                  a measure of your overall suitability for the role.
                </p>
              </div>
            </div>

            <div className="results-columns">

              <div className="result-section">
                <h3>Skills found in your resume</h3>

                <p className="result-description">
                  Required skills identified in your resume.
                </p>

                {result.skillAnalysis.required.matched_skills.length === 0
                  ? <p className="empty-result">No matching required skills were identified.</p>
                  : result.skillAnalysis.required.matched_skills.map(skill => (
                      <span className="skill matched" key={skill}>
                        {skill}
                      </span>
                    ))
                }
              </div>

              <div className="result-section">
                <h3>Skills not yet identified</h3>

                <p className="result-description">
                  Required skills that weren't found in your resume.
                </p>

                {result.skillAnalysis.required.missing_skills.length === 0
                  ? <p className="empty-result">All identified required skills were found.</p>
                  : result.skillAnalysis.required.missing_skills.map(skill => (
                      <span className="skill missing" key={skill}>
                        {skill}
                      </span>
                    ))
                }
              </div>

              <div className="result-section">
                <h3>Additional skills in the job description</h3>

                <p className="result-description">
                  Preferred skills mentioned by the employer.
                </p>

                {result.skillAnalysis.preferred.matched_skills.length === 0 &&
                 result.skillAnalysis.preferred.missing_skills.length === 0
                  ? <p className="empty-result">No preferred skills were identified.</p>
                  : <>
                      {result.skillAnalysis.preferred.matched_skills.map(skill => (
                        <span className="skill matched" key={skill}>
                          {skill}
                        </span>
                      ))}

                      {result.skillAnalysis.preferred.missing_skills.map(skill => (
                        <span className="skill missing" key={skill}>
                          {skill}
                        </span>
                      ))}
                    </>
                }
              </div>

              <div className="result-section">
                <h3>Technologies identified</h3>

                <p className="result-description">
                  Technologies recognised in your resume.
                </p>

                {result.detectedTechnologies.length === 0
                  ? <p className="empty-result">No technologies were identified.</p>
                  : result.detectedTechnologies.map(tech => (
                      <span className="skill technology" key={tech}>
                        {tech}
                      </span>
                    ))
                }
              </div>

            </div>

            <div className="gaps-section">
              <h3>Areas you could work on</h3>

              {result.gaps.length === 0
                ? <p>No specific skill gaps were identified in this comparison.</p>
                : result.gaps.map((gap, index) => (
                    <p key={index}>{gap.message}</p>
                  ))
              }
            </div>

            <p className="results-note">
              This comparison is a starting point. If you have experience
              with a skill that wasn't recognised, consider whether it
              could be made clearer in your resume. Only include skills
              that genuinely reflect your experience.
            </p>

            <div className="download-section">
              <h3>Ready to take the next step?</h3>

              <p>
                Generate a tailored version of your resume,
                with relevant skills prioritised for the role.
              </p>

              <button
                className="analyse-button"
                onClick={downloadTailoredResume}
                disabled={downloading || loading}
              >
                {downloading
                  ? 'Preparing your resume...'
                  : 'Download tailored resume'}

                {!downloading && <span>↓</span>}
              </button>
            </div>

          </section>
        )}

        <section className="about-project">
          <p className="eyebrow">WHY I STARTED THIS PROJECT</p>

          <h2>A little about Resume Optimiser</h2>

          <p>
            Finding a job is already challenging. Tailoring your resume
            for every application can make the process even more
            time-consuming, something I've experienced myself as a
            university student and job seeker.
          </p>

          <p>
            I started building Resume Optimiser to make that process
            a little easier. The idea is to help job seekers understand
            how well their resume aligns with a particular job
            description, identify skills they might be missing and
            see where they could improve before applying.
          </p>

          <p>
            This project is currently a work in progress, with a focus
            on building the core resume analysis functionality first.
          </p>
        </section>

      </main>

      <footer>
        <span>resume optimiser.</span>
        <span>Built as an independent software project.</span>
      </footer>

    </div>
  )
}

export default App
