// ResumeInsight Enhanced JavaScript

// ============================================
// Mobile Sidebar Functionality
// ============================================
document.addEventListener('DOMContentLoaded', function() {
  const mobileMenuBtn = document.getElementById('mobileMenuBtn')
  const mobileSidebar = document.getElementById('mobileSidebar')
  const mobileSidebarOverlay = document.getElementById('mobileSidebarOverlay')
  const closeSidebarBtn = document.getElementById('closeSidebarBtn')
  
  // Open sidebar
  function openSidebar() {
    mobileSidebar.classList.add('open')
    mobileSidebarOverlay.classList.add('show')
    document.body.classList.add('sidebar-open')
  }
  
  // Close sidebar
  function closeSidebar() {
    mobileSidebar.classList.remove('open')
    mobileSidebarOverlay.classList.remove('show')
    document.body.classList.remove('sidebar-open')
  }
  
  // Event listeners
  if (mobileMenuBtn) {
    mobileMenuBtn.addEventListener('click', openSidebar)
  }
  
  if (closeSidebarBtn) {
    closeSidebarBtn.addEventListener('click', closeSidebar)
  }
  
  if (mobileSidebarOverlay) {
    mobileSidebarOverlay.addEventListener('click', closeSidebar)
  }
  
  // Close sidebar when clicking a link (except external links)
  const sidebarLinks = mobileSidebar?.querySelectorAll('a')
  if (sidebarLinks) {
    sidebarLinks.forEach(link => {
      link.addEventListener('click', function(e) {
        // Don't close if it's opening a new tab or external link
        if (!this.target || this.target === '_self') {
          closeSidebar()
        }
      })
    })
  }
  
  // Close sidebar on ESC key
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape' && mobileSidebar?.classList.contains('open')) {
      closeSidebar()
    }
  })
  
  // Highlight active page in sidebar
  const currentPath = window.location.pathname
  if (sidebarLinks) {
    sidebarLinks.forEach(link => {
      if (link.getAttribute('href') === currentPath) {
        link.classList.add('active')
      }
    })
  }
})

// ============================================
// Main Application Logic
// ============================================
let resumeText = ""
let jobDescriptionText = ""
let resumeFilename = ""
let currentAnalysis = null
let resumeId = null
let isAnalyzing = false

// Utility functions
function showNotification(message, type = 'info') {
  const notification = document.createElement('div')
  notification.className = `fixed top-4 right-4 z-50 p-4 rounded-lg shadow-lg animate-slide-up ${
    type === 'success' ? 'bg-green-600 text-white' : 
    type === 'error' ? 'bg-red-600 text-white' : 
    type === 'warning' ? 'bg-yellow-600 text-white' : 
    'bg-blue-600 text-white'
  }`
  notification.textContent = message
  document.body.appendChild(notification)
  
  setTimeout(() => {
    notification.remove()
  }, 5000)
}

function setLoadingState(isLoading, message = 'Processing...') {
  const loadingContainer = document.getElementById('loadingContainer')
  const loadingMessage = loadingContainer?.querySelector('p')
  
  if (loadingContainer) {
    if (isLoading) {
      loadingContainer.classList.remove('hidden')
      if (loadingMessage) loadingMessage.textContent = message
    } else {
      loadingContainer.classList.add('hidden')
    }
  }
  
  // Disable/enable buttons during loading
  const buttons = ['analyzeBtn', 'enhanceBtn', 'coverLetterBtn', 'interviewBtn']
  buttons.forEach(btnId => {
    const btn = document.getElementById(btnId)
    if (btn) btn.disabled = isLoading
  })
  
  isAnalyzing = isLoading
}

function handleResumeUpload(event) {
  const file = event.target.files[0]
  if (!file) return

  // Validate file type
  const allowedTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain']
  if (!allowedTypes.includes(file.type)) {
    showNotification('Please upload a PDF, DOCX, or TXT file', 'error')
    return
  }

  // Validate file size (50MB limit)
  if (file.size > 50 * 1024 * 1024) {
    showNotification('File size must be less than 50MB', 'error')
    return
  }

  const formData = new FormData()
  formData.append("file", file)

  const statusElement = document.getElementById("resumeStatus")
  statusElement.innerHTML = '<span class="text-blue-400 shimmer">📄 Uploading resume...</span>'

  fetch("/api/upload", { 
    method: "POST", 
    body: formData,
    timeout: 30000 // 30 seconds timeout
  })
    .then(async (res) => {
      if (!res.ok) {
        throw new Error(`HTTP ${res.status}: ${res.statusText}`)
      }
      return res.json()
    })
    .then((data) => {
      if (data.success) {
        resumeText = data.text
        resumeId = data.resume_id
        resumeFilename = data.filename
        const wordCount = data.text.split(/\s+/).length
        const fileSize = (file.size / 1024).toFixed(1)
        statusElement.innerHTML = `
          <div class="bg-green-500/10 border border-green-500/30 rounded-lg p-3 flex items-start gap-3">
            <svg class="w-5 h-5 text-green-400 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
            <div class="flex-1">
              <p class="text-green-400 font-semibold text-sm">${data.filename}</p>
              <p class="text-gray-400 text-xs mt-1">${wordCount.toLocaleString()} words • ${fileSize} KB</p>
            </div>
          </div>
        `
        showNotification('Resume uploaded successfully!', 'success')
        updateAnalyzeButton()
        updateProgressBar()
      } else {
        statusElement.innerHTML = `<span class="text-red-400">❌ ${data.error}</span>`
        showNotification(data.error, 'error')
      }
    })
    .catch((err) => {
      console.error('Upload error:', err)
      statusElement.innerHTML = `<span class="text-red-400">❌ Upload failed: ${err.message}</span>`
      showNotification('Upload failed. Please try again.', 'error')
    })
}

function handleJobTextChange() {
  const textarea = document.getElementById("jobDescription")
  const text = textarea.value.trim()
  
  if (text.length > 0) {
    jobDescriptionText = text
    const wordCount = text.split(/\s+/).length
    const charCount = text.length
    document.getElementById("jobStatus").innerHTML = `
      <div class="bg-cyan-500/10 border border-cyan-500/30 rounded-lg p-3 flex items-start gap-3">
        <svg class="w-5 h-5 text-cyan-400 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
        </svg>
        <div class="flex-1">
          <p class="text-cyan-400 font-semibold text-sm">Job description ready</p>
          <p class="text-gray-400 text-xs mt-1">${wordCount.toLocaleString()} words • ${charCount.toLocaleString()} characters</p>
        </div>
      </div>
    `
    updateAnalyzeButton()
    updateProgressBar()
  } else {
    jobDescriptionText = ""
    document.getElementById("jobStatus").innerHTML = ""
    updateAnalyzeButton()
    updateProgressBar()
  }
}

function updateAnalyzeButton() {
  const btn = document.getElementById("analyzeBtn")
  const enhanceBtn = document.getElementById("enhanceBtn")
  const coverLetterBtn = document.getElementById("coverLetterBtn")
  const interviewBtn = document.getElementById("interviewBtn")
  if (resumeText && jobDescriptionText) {
    btn.disabled = false
    enhanceBtn.disabled = false
    coverLetterBtn.disabled = false
    interviewBtn.disabled = false
  }
}

function analyzeDocuments() {
  if (!resumeText || !jobDescriptionText) {
    showNotification("Please upload both resume and add job description", 'warning')
    return
  }

  if (isAnalyzing) {
    showNotification("Analysis is already in progress", 'info')
    return
  }

  const language = document.getElementById("language")?.value || "English"
  isAnalyzing = true

  // ── Fullscreen animation overlay ──
  const overlay = document.createElement('div')
  overlay.id = 'analyzeOverlay'
  overlay.style.cssText = `
    position:fixed;inset:0;z-index:9999;
    background:linear-gradient(135deg,#0f172a 0%,#1e1b4b 50%,#0f172a 100%);
    display:flex;flex-direction:column;align-items:center;justify-content:center;
    gap:2rem;animation:fadeIn .4s ease;
  `
  const steps = [
    { icon: '📄', label: 'Reading your resume…' },
    { icon: '🔍', label: 'Scanning for skills…' },
    { icon: '🤖', label: 'Running AI analysis…' },
    { icon: '📊', label: 'Calculating match score…' },
    { icon: '✨', label: 'Generating insights…' },
  ]
  overlay.innerHTML = `
    <style>
      @keyframes fadeIn{from{opacity:0}to{opacity:1}}
      @keyframes spin{to{transform:rotate(360deg)}}
      @keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}
      @keyframes barFill{from{width:0}to{width:100%}}
      .analyze-step{display:flex;align-items:center;gap:1rem;padding:.75rem 1.5rem;border-radius:1rem;
        background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);
        transition:all .4s;opacity:.4;transform:translateX(-20px);min-width:280px;}
      .analyze-step.active{opacity:1;transform:translateX(0);
        background:rgba(99,102,241,.15);border-color:rgba(99,102,241,.4);}
      .analyze-step.done{opacity:.6;transform:translateX(0);}
      .step-icon{font-size:1.5rem;width:2.5rem;text-align:center;}
      .step-label{color:#e2e8f0;font-family:Poppins,sans-serif;font-weight:500;font-size:.95rem;}
      .step-check{margin-left:auto;color:#4ade80;font-size:1.2rem;}
      .ring-spinner{width:56px;height:56px;border:4px solid rgba(99,102,241,.2);
        border-top-color:#6366f1;border-radius:50%;animation:spin 1s linear infinite;}
    </style>
    <div style="text-align:center;margin-bottom:1rem;">
      <div class="ring-spinner" style="margin:0 auto 1.5rem;"></div>
      <h2 style="color:#e2e8f0;font-family:Poppins,sans-serif;font-size:1.5rem;font-weight:700;margin:0 0 .5rem;">
        Analyzing Your Resume
      </h2>
      <p style="color:#94a3b8;font-family:Poppins,sans-serif;font-size:.9rem;margin:0;">
        Our AI is working hard — this takes about 15–30 seconds
      </p>
    </div>
    <div id="analyzeSteps" style="display:flex;flex-direction:column;gap:.75rem;">
      ${steps.map((s,i) => `
        <div class="analyze-step" id="astep${i}">
          <span class="step-icon">${s.icon}</span>
          <span class="step-label">${s.label}</span>
          <span class="step-check" id="acheck${i}" style="display:none;">✓</span>
        </div>
      `).join('')}
    </div>
    <div style="width:280px;height:6px;background:rgba(255,255,255,.1);border-radius:3px;overflow:hidden;margin-top:1rem;">
      <div id="analyzeBar" style="height:100%;background:linear-gradient(90deg,#6366f1,#a78bfa);border-radius:3px;width:0;transition:width .6s ease;"></div>
    </div>
    <p id="analyzeStatusText" style="color:#64748b;font-family:Poppins,sans-serif;font-size:.8rem;margin:0;">
      Powered by ResumeInsight
    </p>
  `
  document.body.appendChild(overlay)

  // Animate through steps
  let currentStep = 0
  const totalSteps = steps.length
  function activateStep(i) {
    if (i > 0) {
      document.getElementById(`astep${i-1}`)?.classList.replace('active','done')
      document.getElementById(`acheck${i-1}`).style.display = 'inline'
    }
    const el = document.getElementById(`astep${i}`)
    el?.classList.add('active')
    document.getElementById('analyzeBar').style.width = `${Math.round(((i+1)/totalSteps)*80)}%`
  }
  activateStep(0)
  const stepInterval = setInterval(() => {
    currentStep++
    if (currentStep < totalSteps) {
      activateStep(currentStep)
    } else {
      clearInterval(stepInterval)
    }
  }, 2200)

  // Disable button
  const btn = document.getElementById('analyzeBtn')
  if (btn) btn.disabled = true

  const controller = new AbortController()
  const timeoutId = setTimeout(() => controller.abort(), 90000)

  fetch("/api/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      resume_text: resumeText,
      job_description: jobDescriptionText,
      language: language,
      resume_id: resumeId,
    }),
    signal: controller.signal
  })
    .then(async (res) => {
      clearTimeout(timeoutId)
      if (!res.ok) throw new Error(`Analysis failed: ${res.status} ${res.statusText}`)
      return res.json()
    })
    .then((data) => {
      clearInterval(stepInterval)
      if (data.success) {
        // Complete bar & steps
        for (let i = currentStep; i < totalSteps; i++) {
          document.getElementById(`astep${i}`)?.classList.add('done')
          document.getElementById(`acheck${i}`).style.display = 'inline'
        }
        document.getElementById('analyzeBar').style.width = '100%'
        document.getElementById('analyzeStatusText').textContent = '✅ Analysis complete! Redirecting…'

        // Store result and redirect
        try {
          sessionStorage.setItem('resumeAnalysis', JSON.stringify(data.analysis))
          sessionStorage.setItem('analysisMeta', JSON.stringify({
            filename: resumeFilename,
            timestamp: new Date().toISOString()
          }))
        } catch(e) { console.warn('sessionStorage unavailable', e) }

        setTimeout(() => { window.location.href = '/results' }, 900)
      } else {
        throw new Error(data.error || 'Analysis failed')
      }
    })
    .catch((err) => {
      clearInterval(stepInterval)
      overlay.remove()
      if (btn) btn.disabled = false
      isAnalyzing = false
      if (err.name === 'AbortError') {
        showNotification('Analysis timed out. Please try again.', 'error')
      } else {
        showNotification(`Analysis failed: ${err.message}`, 'error')
      }
    })
}

function displayResults(analysis) {
  console.log("DEBUG - Full Analysis Object:", analysis)
  console.log("DEBUG - Analysis Keys:", Object.keys(analysis))
  
  // Animate scores
  animateScore("overallScore", analysis.overall_score)
  animateScore("skillScore", analysis.skill_match)
  animateScore("experienceScore", analysis.experience_fit)
  animateScore("atsScore", analysis.ats_score)

  // Executive Summary with enhanced formatting
  const summaryEl = document.getElementById("summary")
  summaryEl.innerHTML = `
    <div class="space-y-3">
      <p class="text-gray-300 leading-relaxed">${analysis.summary}</p>
      <div class="grid grid-cols-2 gap-4 mt-4 pt-4 border-t border-slate-600/30">
        <div class="text-center">
          <div class="text-2xl font-bold text-cyan-400">${analysis.overall_score}%</div>
          <div class="text-xs text-gray-400 mt-1">Match Score</div>
        </div>
        <div class="text-center">
          <div class="text-2xl font-bold text-green-400">${analysis.matched_skills?.length || 0}</div>
          <div class="text-xs text-gray-400 mt-1">Skills Matched</div>
        </div>
      </div>
    </div>
  `

  // Key Strengths with ENHANCED BOLD UI
  const strengthsList = document.getElementById("strengths")
  strengthsList.innerHTML = ""
  if (analysis.strengths && analysis.strengths.length > 0) {
    analysis.strengths.forEach((strength, index) => {
      const li = document.createElement("li")
      li.className = "flex items-start gap-4 text-gray-200 bg-gradient-to-r from-green-500/20 to-emerald-500/20 p-5 rounded-2xl border-2 border-green-500/30 hover:border-green-400/50 hover:scale-[1.02] transition-all duration-300 shadow-lg hover:shadow-green-500/20 animate-slide-up"
      li.style.animationDelay = `${index * 0.1}s`
      li.innerHTML = `
        <div class="flex-shrink-0 w-10 h-10 bg-gradient-to-br from-green-500 to-emerald-500 rounded-xl flex items-center justify-center shadow-lg">
          <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7"></path>
          </svg>
        </div>
        <span class="flex-1 font-bold text-base leading-relaxed">${strength}</span>
      `
      strengthsList.appendChild(li)
    })
  } else {
    strengthsList.innerHTML = '<li class="text-gray-500 text-base font-semibold">No specific strengths identified</li>'
  }

  // Areas for Improvement with ENHANCED BOLD UI
  const gapsList = document.getElementById("gaps")
  gapsList.innerHTML = ""
  if (analysis.gaps && analysis.gaps.length > 0) {
    analysis.gaps.forEach((gap, index) => {
      const li = document.createElement("li")
      li.className = "flex items-start gap-4 text-gray-200 bg-gradient-to-r from-orange-500/20 to-yellow-500/20 p-5 rounded-2xl border-2 border-orange-500/30 hover:border-orange-400/50 hover:scale-[1.02] transition-all duration-300 shadow-lg hover:shadow-orange-500/20 animate-slide-up"
      li.style.animationDelay = `${index * 0.1}s`
      li.innerHTML = `
        <div class="flex-shrink-0 w-10 h-10 bg-gradient-to-br from-orange-500 to-yellow-500 rounded-xl flex items-center justify-center shadow-lg animate-pulse">
          <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path>
          </svg>
        </div>
        <span class="flex-1 font-bold text-base leading-relaxed">${gap}</span>
      `
      gapsList.appendChild(li)
    })
  } else {
    gapsList.innerHTML = '<li class="text-gray-500 text-base font-semibold">No gaps identified</li>'
  }

  // AI Recommendations with ENHANCED BOLD UI
  const suggestionsList = document.getElementById("suggestions")
  suggestionsList.innerHTML = ""
  if (analysis.suggestions && analysis.suggestions.length > 0) {
    analysis.suggestions.forEach((suggestion, index) => {
      const li = document.createElement("li")
      li.className = "flex items-start gap-4 text-gray-200 bg-gradient-to-r from-blue-500/20 to-cyan-500/20 p-5 rounded-2xl border-2 border-blue-500/30 hover:border-blue-400/50 hover:scale-[1.02] transition-all duration-300 shadow-lg hover:shadow-blue-500/20 animate-slide-up"
      li.style.animationDelay = `${index * 0.1}s`
      li.innerHTML = `
        <div class="flex-shrink-0 w-10 h-10 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-xl flex items-center justify-center shadow-lg">
          <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
          </svg>
        </div>
        <span class="flex-1 font-bold text-base leading-relaxed">${suggestion}</span>
      `
      suggestionsList.appendChild(li)
    })
  } else {
    suggestionsList.innerHTML = '<li class="text-gray-500 text-base font-semibold">No recommendations available</li>'
  }

  // Matched Skills with ENHANCED BOLD UI
  const matchedContainer = document.getElementById("matchedSkills")
  const matchedEmptyEl = document.getElementById("matchedSkillsEmpty")
  matchedContainer.innerHTML = ""
  
  console.log("DEBUG - Matched Skills:", analysis.matched_skills)
  
  if (analysis.matched_skills && analysis.matched_skills.length > 0) {
    matchedEmptyEl?.classList.add("hidden")
    analysis.matched_skills.forEach((skill, index) => {
      const tag = document.createElement("span")
      tag.className = "inline-flex items-center gap-2 px-5 py-3 bg-gradient-to-r from-purple-500/30 to-pink-500/30 border-2 border-purple-400/50 text-purple-200 rounded-xl font-bold text-base shadow-lg shadow-purple-500/20 hover:scale-110 hover:shadow-purple-500/40 transition-all duration-300 animate-slide-up"
      tag.style.animationDelay = `${index * 0.05}s`
      tag.innerHTML = `
        <svg class="w-5 h-5 text-purple-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7"></path>
        </svg>
        <span class="font-black">${skill}</span>
      `
      matchedContainer.appendChild(tag)
    })
  } else {
    console.warn("No matched skills found in analysis")
    matchedEmptyEl?.classList.remove("hidden")
  }

  // Missing Skills with ENHANCED BOLD UI
  const missingContainer = document.getElementById("missingSkills")
  const missingEmptyEl = document.getElementById("missingSkillsEmpty")
  const missingJumpEl = document.getElementById("missingSkillsJump")
  missingContainer.innerHTML = ""
  
  console.log("DEBUG - Missing Skills:", analysis.missing_skills)
  
  if (analysis.missing_skills && analysis.missing_skills.length > 0) {
    missingEmptyEl?.classList.add("hidden")
    missingJumpEl?.classList.remove("hidden")
    analysis.missing_skills.forEach((skill, index) => {
      const tag = document.createElement("span")
      tag.className = "inline-flex items-center gap-2 px-5 py-3 bg-gradient-to-r from-red-500/30 to-orange-500/30 border-2 border-red-400/50 text-red-200 rounded-xl font-bold text-base shadow-lg shadow-red-500/20 hover:scale-110 hover:shadow-red-500/40 transition-all duration-300 animate-slide-up animate-pulse"
      tag.style.animationDelay = `${index * 0.05}s`
      tag.innerHTML = `
        <svg class="w-5 h-5 text-red-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path>
        </svg>
        <span class="font-black">${skill}</span>
      `
      missingContainer.appendChild(tag)
    })
  } else {
    console.warn("No missing skills found in analysis")
    missingEmptyEl?.classList.remove("hidden")
  }

  // Additional Insights (if available)
  const additionalInsights = document.getElementById("additionalInsights")
  if (analysis.ats_compatibility || analysis.format_quality || analysis.keywords_density) {
    additionalInsights?.classList.remove("hidden")
    
    if (analysis.ats_compatibility) {
      document.getElementById("atsCompatibility").textContent = analysis.ats_compatibility
    }
    if (analysis.format_quality) {
      document.getElementById("formatQuality").textContent = analysis.format_quality
    }
    if (analysis.keywords_density) {
      document.getElementById("keywordsDensity").textContent = analysis.keywords_density
    }
  }

  // Populate Career Section with AI-generated insights
  populateCareerSection(analysis)
  
  // Populate Learning Resources
  populateLearningResources(analysis)
  
  // Populate Interview Preparation
  populateInterviewPrep(analysis)
  
  // Populate Salary Insights
  populateSalaryInsights(analysis)
  
  // Populate Action Items
  populateActionItems(analysis)

  // Show results container with smooth scroll
  const resultsContainer = document.getElementById("resultsContainer")
  resultsContainer.classList.remove("hidden")
  
  // Smooth scroll to results
  setTimeout(() => {
    resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }, 300)

  // Auto-trigger Skill Gap Analysis
  analyzeSkillGap()

  // Show success notification
  showNotification('Analysis complete! Review your detailed report below.', 'success')
}

function populateCareerSection(analysis) {
  const careerSection = document.getElementById("careerSection")
  careerSection.classList.remove("hidden")
  
  // Determine experience level based on overall score and skills
  const experienceLevel = determineExperienceLevel(analysis)
  document.getElementById("experienceLevel").textContent = experienceLevel.level
  document.getElementById("experienceLevelDesc").textContent = experienceLevel.description
  
  // Job level match
  const jobMatch = calculateJobLevelMatch(analysis)
  document.getElementById("jobLevelMatch").textContent = jobMatch.match
  document.getElementById("jobLevelMatchDesc").textContent = jobMatch.description
  
  // Years of experience estimation
  const yearsExp = estimateYearsExperience(analysis)
  document.getElementById("yearsExperience").textContent = yearsExp
  
  // Career progression suggestions
  const progressionList = document.getElementById("careerProgressionList")
  progressionList.innerHTML = ""
  const progressions = generateCareerProgressions(analysis)
  progressions.forEach(item => {
    const li = document.createElement("li")
    li.className = "flex items-start gap-2"
    li.innerHTML = `
      <svg class="w-4 h-4 text-indigo-400 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path>
      </svg>
      <span>${item}</span>
    `
    progressionList.appendChild(li)
  })
}

function populateLearningResources(analysis) {
  const resourcesContainer = document.getElementById("learningResources")
  const emptyEl = document.getElementById("learningResourcesEmpty")
  resourcesContainer.innerHTML = ""
  
  const missingSkills = analysis.missing_skills || []
  
  if (missingSkills.length === 0) {
    emptyEl.classList.remove("hidden")
    return
  }
  
  emptyEl.classList.add("hidden")
  
  // Generate learning resources for top missing skills (limit to 5)
  const topSkills = missingSkills.slice(0, 5)
  topSkills.forEach((skill, index) => {
    const resource = generateLearningResource(skill, index)
    resourcesContainer.innerHTML += resource
  })
}

function generateLearningResource(skill, index) {
  const priorities = ["Critical", "High", "Medium", "Important", "Recommended"]
  const times = ["2-4 weeks", "1-2 months", "3-6 weeks", "1-3 months", "2-3 weeks"]
  const priority = priorities[index % priorities.length]
  const time = times[index % times.length]
  
  const priorityColors = {
    "Critical": "red",
    "High": "orange",
    "Medium": "yellow",
    "Important": "blue",
    "Recommended": "green"
  }
  
  const color = priorityColors[priority]
  
  return `
    <div class="bg-slate-800/50 rounded-xl p-5 border border-emerald-500/20 hover:border-emerald-500/40 transition">
      <div class="flex items-start justify-between mb-3">
        <div>
          <h4 class="font-semibold text-white text-lg">${skill}</h4>
          <div class="flex items-center gap-2 mt-2">
            <span class="px-2 py-1 bg-${color}-500/20 text-${color}-400 text-xs font-semibold rounded-full">
              ${priority} Priority
            </span>
            <span class="text-xs text-gray-400">⏱️ ${time}</span>
          </div>
        </div>
      </div>
      <p class="text-gray-400 text-sm mb-4">${getSkillDescription(skill)}</p>
      <div class="space-y-2">
        <div class="text-xs font-semibold text-emerald-400 mb-2">📖 Recommended Resources:</div>
        ${getResourceLinks(skill)}
      </div>
    </div>
  `
}

function getSkillDescription(skill) {
  const descriptions = {
    "Python": "Essential programming language for backend development, data science, and automation",
    "JavaScript": "Core language for web development, used in frontend and backend (Node.js)",
    "React": "Popular JavaScript library for building interactive user interfaces",
    "SQL": "Database query language crucial for data manipulation and analysis",
    "Docker": "Containerization platform for consistent development and deployment",
    "AWS": "Leading cloud platform providing scalable infrastructure and services",
    "Git": "Version control system essential for collaborative software development",
    "default": `High-demand skill valued in modern ${skill.includes('Cloud') ? 'cloud' : skill.includes('Data') ? 'data' : 'tech'} environments`
  }
  return descriptions[skill] || descriptions.default.replace('tech', skill.toLowerCase())
}

function getResourceLinks(skill) {
  return `
    <div class="flex flex-wrap gap-2">
      <a href="https://www.coursera.org/search?query=${encodeURIComponent(skill)}" target="_blank" class="text-xs bg-slate-700/50 hover:bg-slate-700 text-gray-300 px-3 py-1.5 rounded-lg transition flex items-center gap-1">
        <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"></path></svg>
        Coursera
      </a>
      <a href="https://www.udemy.com/courses/search/?q=${encodeURIComponent(skill)}" target="_blank" class="text-xs bg-slate-700/50 hover:bg-slate-700 text-gray-300 px-3 py-1.5 rounded-lg transition flex items-center gap-1">
        <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z"></path></svg>
        Udemy
      </a>
      <a href="https://www.youtube.com/results?search_query=${encodeURIComponent(skill + ' tutorial')}" target="_blank" class="text-xs bg-slate-700/50 hover:bg-slate-700 text-gray-300 px-3 py-1.5 rounded-lg transition flex items-center gap-1">
        <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
        YouTube
      </a>
    </div>
  `
}

function populateInterviewPrep(analysis) {
  const section = document.getElementById("interviewPrepSection")
  section.classList.remove("hidden")
  
  const questionsContainer = document.getElementById("interviewQuestions")
  questionsContainer.innerHTML = ""
  
  const questions = generateInterviewQuestions(analysis)
  questions.forEach((q, index) => {
    const qDiv = document.createElement("div")
    qDiv.className = "bg-slate-800/50 rounded-lg p-4 border border-amber-500/20 animate-slide-up"
    qDiv.style.animationDelay = `${index * 0.1}s`
    qDiv.innerHTML = `
      <div class="flex items-start gap-3">
        <div class="flex-shrink-0 w-6 h-6 bg-amber-500/20 rounded-full flex items-center justify-center text-amber-400 text-xs font-bold">
          ${index + 1}
        </div>
        <div class="flex-1">
          <p class="text-gray-200 font-medium mb-2">${q.question}</p>
          <p class="text-gray-400 text-sm">${q.tip}</p>
        </div>
      </div>
    `
    questionsContainer.appendChild(qDiv)
  })
}

function populateSalaryInsights(analysis) {
  const section = document.getElementById("salaryInsightsSection")
  section.classList.remove("hidden")
  
  const salary = estimateSalary(analysis)
  document.getElementById("salaryRange").textContent = salary.range
  document.getElementById("marketDemand").textContent = salary.demand
  document.getElementById("competitionLevel").textContent = salary.competition
  
  const insightsList = document.getElementById("industryInsightsList")
  insightsList.innerHTML = ""
  salary.insights.forEach(insight => {
    const li = document.createElement("li")
    li.className = "flex items-start gap-2"
    li.innerHTML = `
      <svg class="w-4 h-4 text-rose-400 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path>
      </svg>
      <span>${insight}</span>
    `
    insightsList.appendChild(li)
  })
}

function populateActionItems(analysis) {
  const section = document.getElementById("actionItemsSection")
  section.classList.remove("hidden")
  
  const actionsList = document.getElementById("actionItemsList")
  actionsList.innerHTML = ""
  
  const actions = generateActionItems(analysis)
  actions.forEach((action, index) => {
    const priority = action.priority || "Medium"
    const priorityColors = {
      "High": { bg: "red-500/10", border: "red-500/30", text: "red-400" },
      "Medium": { bg: "yellow-500/10", border: "yellow-500/30", text: "yellow-400" },
      "Low": { bg: "green-500/10", border: "green-500/30", text: "green-400" }
    }
    const colors = priorityColors[priority]
    
    const actionDiv = document.createElement("div")
    actionDiv.className = `bg-${colors.bg} border border-${colors.border} rounded-xl p-4 animate-slide-up`
    actionDiv.style.animationDelay = `${index * 0.1}s`
    actionDiv.innerHTML = `
      <div class="flex items-start gap-3">
        <div class="flex-shrink-0">
          <div class="w-6 h-6 bg-${colors.bg} border-2 border-${colors.border} rounded-full"></div>
        </div>
        <div class="flex-1">
          <div class="flex items-center gap-2 mb-2">
            <h4 class="font-semibold text-white">${action.title}</h4>
            <span class="px-2 py-0.5 bg-${colors.bg} text-${colors.text} text-xs font-semibold rounded-full">
              ${priority}
            </span>
          </div>
          <p class="text-gray-300 text-sm">${action.description}</p>
        </div>
      </div>
    `
    actionsList.appendChild(actionDiv)
  })
}

// Helper functions for AI-powered insights
function determineExperienceLevel(analysis) {
  const score = analysis.overall_score || 0
  if (score >= 85) return { level: "Senior", description: "Extensive experience demonstrated" }
  if (score >= 70) return { level: "Mid-Level", description: "Solid professional experience" }
  if (score >= 50) return { level: "Junior+", description: "Growing professional experience" }
  return { level: "Entry-Level", description: "Beginning professional journey" }
}

function calculateJobLevelMatch(analysis) {
  const score = analysis.overall_score || 0
  if (score >= 80) return { match: "Excellent Fit", description: "Highly aligned with requirements" }
  if (score >= 65) return { match: "Good Fit", description: "Well-matched to position" }
  if (score >= 50) return { match: "Moderate Fit", description: "Some gaps to address" }
  return { match: "Developing Fit", description: "Growth opportunity" }
}

function estimateYearsExperience(analysis) {
  const matchedSkills = (analysis.matched_skills || []).length
  const score = analysis.overall_score || 0
  const yearsEstimate = Math.max(0, Math.floor((matchedSkills / 3) + (score / 20) - 2))
  return `${yearsEstimate}-${yearsEstimate + 2} years`
}

function generateCareerProgressions(analysis) {
  const progressions = [
    "Focus on mastering core technical skills to advance to senior positions",
    "Develop leadership and mentoring capabilities for management track",
    "Build expertise in emerging technologies aligned with industry trends",
    "Consider obtaining relevant certifications to validate your skills",
    "Expand your professional network through conferences and communities"
  ]
  return progressions.slice(0, 4)
}

function generateInterviewQuestions(analysis) {
  return [
    {
      question: "Tell me about your most significant technical achievement.",
      tip: "Use the STAR method and focus on measurable impact and your specific role"
    },
    {
      question: "How do you handle conflicting priorities in your work?",
      tip: "Demonstrate your time management skills and decision-making process"
    },
    {
      question: "Describe a time when you had to learn a new technology quickly.",
      tip: "Highlight your adaptability and self-learning capabilities"
    },
    {
      question: "What interests you most about this position and our company?",
      tip: "Show you've researched the company and align your goals with theirs"
    },
    {
      question: "Where do you see yourself in 3-5 years?",
      tip: "Connect your career aspirations with growth opportunities at the company"
    }
  ]
}

function estimateSalary(analysis) {
  const score = analysis.overall_score || 0
  const matchedSkills = (analysis.matched_skills || []).length
  
  let baseRange = "$50k-$70k"
  let demand = "Moderate"
  let competition = "Medium"
  
  if (score >= 80 && matchedSkills >= 10) {
    baseRange = "$90k-$130k"
    demand = "High"
    competition = "Low"
  } else if (score >= 65 && matchedSkills >= 7) {
    baseRange = "$70k-$100k"
    demand = "Good"
    competition = "Medium"
  } else if (score >= 50) {
    baseRange = "$55k-$80k"
    demand = "Moderate"
    competition = "High"
  }
  
  return {
    range: baseRange,
    demand: demand,
    competition: competition,
    insights: [
      "Your skill set aligns well with current market demands",
      "Companies are actively hiring for professionals with your background",
      "Consider negotiating based on your matched skills and experience",
      "Remote opportunities may offer 10-20% higher compensation",
      "Continuous upskilling can increase earning potential by 15-30%"
    ]
  }
}

function generateActionItems(analysis) {
  const actions = []
  const score = analysis.overall_score || 0
  const missingSkills = analysis.missing_skills || []
  const gaps = analysis.gaps || []
  
  if (score < 70) {
    actions.push({
      title: "Enhance Resume Content",
      description: "Use our AI-powered enhancement tool to improve your resume's impact and clarity",
      priority: "High"
    })
  }
  
  if (missingSkills.length > 0) {
    actions.push({
      title: `Acquire ${missingSkills.length} Missing Skills`,
      description: "Start with high-priority skills listed in the Learning Resources section above",
      priority: "High"
    })
  }
  
  actions.push({
    title: "Generate Tailored Cover Letter",
    description: "Create a compelling cover letter that highlights your matching qualifications",
    priority: "Medium"
  })
  
  actions.push({
    title: "Practice Interview Responses",
    description: "Prepare answers for the common questions listed above using the STAR method",
    priority: "Medium"
  })
  
  if (gaps.length > 2) {
    actions.push({
      title: "Address Resume Gaps",
      description: "Review and improve the areas identified in 'Areas for Improvement' section",
      priority: "High"
    })
  }
  
  actions.push({
    title: "Track Your Applications",
    description: "Use the Job Tracker to monitor your applications and follow-ups",
    priority: "Low"
  })
  
  return actions.slice(0, 5)
}

function animateScore(elementId, targetScore) {
  const element = document.getElementById(elementId)
  const duration = 1000
  const start = Date.now()

  function update() {
    const elapsed = Date.now() - start
    const progress = Math.min(elapsed / duration, 1)
    const currentScore = Math.floor(targetScore * progress)
    element.textContent = currentScore

    if (progress < 1) {
      requestAnimationFrame(update)
    }
  }

  update()
}

function enhanceResume() {
  if (!resumeText) {
    alert("Please upload a resume first")
    return
  }

  document.getElementById("loadingContainer").classList.remove("hidden")

  fetch("/api/enhance", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ resume_text: resumeText }),
  })
    .then((res) => res.json())
    .then((data) => {
      document.getElementById("loadingContainer").classList.add("hidden")
      if (data.success) {
        document.getElementById("enhancedContent").textContent = data.enhanced_resume
        document.getElementById("enhancedModal").classList.remove("hidden")
      } else {
        alert("Enhancement failed: " + data.error)
      }
    })
    .catch((err) => {
      document.getElementById("loadingContainer").classList.add("hidden")
      alert("Error: " + err.message)
    })
}

function generateCoverLetter() {
  if (!resumeText || !jobDescriptionText) {
    alert("Please upload both resume and job description")
    return
  }

  document.getElementById("loadingContainer").classList.remove("hidden")

  fetch("/api/cover-letter", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      resume_text: resumeText,
      job_description: jobDescriptionText,
    }),
  })
    .then((res) => res.json())
    .then((data) => {
      document.getElementById("loadingContainer").classList.add("hidden")
      if (data.success) {
        document.getElementById("coverLetterContent").textContent = data.cover_letter
        document.getElementById("coverLetterModal").classList.remove("hidden")
      } else {
        alert("Cover letter generation failed: " + data.error)
      }
    })
    .catch((err) => {
      document.getElementById("loadingContainer").classList.add("hidden")
      alert("Error: " + err.message)
    })
}

function startMockInterview() {
  if (!resumeText || !jobDescriptionText) {
    alert("Please upload both resume and job description")
    return
  }

  document.getElementById("loadingContainer").classList.remove("hidden")

  fetch("/api/mock-interview", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      resume_text: resumeText,
      job_description: jobDescriptionText,
      count: 5,
    }),
  })
    .then((res) => res.json())
    .then((data) => {
      document.getElementById("loadingContainer").classList.add("hidden")
      if (data.success) {
        const questionsHtml = data.questions
          .map((q, i) => `<div class="mb-4"><p class="font-bold text-blue-400">Q${i + 1}: ${q}</p></div>`)
          .join("")
        document.getElementById("interviewContent").innerHTML = questionsHtml
        document.getElementById("interviewModal").classList.remove("hidden")
      } else {
        alert("Interview generation failed: " + data.error)
      }
    })
    .catch((err) => {
      document.getElementById("loadingContainer").classList.add("hidden")
      alert("Error: " + err.message)
    })
}

function closeModal(modalId) {
  document.getElementById(modalId).classList.add("hidden")
}

function copyText(elementId) {
  const text = document.getElementById(elementId).innerText
  navigator.clipboard.writeText(text).then(() => {
    showNotification("Copied to clipboard!", "success")
  })
}

function analyzeSkillGap() {
  if (!resumeText || !jobDescriptionText) return

  const section = document.getElementById("skillGapSection")
  section.classList.remove("hidden")
  
  const skillsContainer = document.getElementById("skillsToLearn")
  const resourcesContainer = document.getElementById("recommendedResources")
  const timelineEl = document.getElementById("skillGapTimeline")
  
  skillsContainer.innerHTML = `<div class="flex items-center gap-2 text-cyan-400 font-bold"><svg class="animate-spin h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg> Analyzing your skill gap...</div>`
  resourcesContainer.innerHTML = ""
  timelineEl.textContent = "--"

  fetch("/api/skill-recommendations", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      resume_text: resumeText,
      job_description: jobDescriptionText
    })
  })
    .then(res => res.json())
    .then(data => {
      if (data.success && data.recommendations) {
        populateSkillGapUI(data.recommendations)
        showNotification('Skill Gap Action Plan ready!', 'success')
      } else {
        throw new Error(data.error || 'Failed to analyze skill gap')
      }
    })
    .catch(err => {
      console.error(err)
      skillsContainer.innerHTML = `<span class="text-red-400 font-semibold">Failed to analyze skill gap.</span>`
    })
}

function populateSkillGapUI(recommendations) {
  const section = document.getElementById("skillGapSection")
  section.classList.remove("hidden")

  const skillsContainer = document.getElementById("skillsToLearn")
  skillsContainer.innerHTML = ""
  const skills = recommendations.skills_to_learn || []
  if (skills.length > 0) {
    skills.forEach((skill, index) => {
      skillsContainer.innerHTML += `
        <span class="inline-block px-5 py-2.5 bg-gradient-to-r from-slate-800 to-slate-700 border border-cyan-500/30 hover:border-cyan-400/60 text-cyan-300 rounded-xl font-bold shadow-lg animate-slide-up transition-all hover:scale-105" style="animation-delay: ${index * 0.1}s">
          ⚡ ${skill}
        </span>
      `
    })
  } else {
    skillsContainer.innerHTML = `<p class="text-gray-400 font-semibold">No critical skills to learn identified.</p>`
  }

  const timelineEl = document.getElementById("skillGapTimeline")
  if (recommendations.timeline_weeks) {
    timelineEl.textContent = `${recommendations.timeline_weeks} Weeks`
  } else {
    timelineEl.textContent = `2-4 Weeks`
  }

  const resourcesContainer = document.getElementById("recommendedResources")
  resourcesContainer.innerHTML = ""
  const resources = recommendations.resources || []
  if (resources.length > 0) {
    resources.forEach((res, index) => {
      resourcesContainer.innerHTML += `
        <div class="bg-gradient-to-br from-slate-800/80 to-slate-800/40 p-5 rounded-2xl border border-slate-600/30 hover:border-cyan-500/50 transition-all shadow-xl animate-slide-up hover:-translate-y-1 hover:shadow-cyan-500/20" style="animation-delay: ${index * 0.1}s">
          <div class="flex items-start gap-4">
            <div class="w-10 h-10 rounded-xl bg-blue-500/20 flex items-center justify-center text-blue-400 shadow-inner">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"></path></svg>
            </div>
            <div>
              <h5 class="font-bold text-gray-200 leading-tight">${res}</h5>
              <a href="https://www.google.com/search?q=${encodeURIComponent(res + ' tutorial course')}" target="_blank" class="text-xs font-semibold text-cyan-400 hover:text-cyan-300 mt-2 inline-flex items-center gap-1 transition-colors">
                Explore Resources 
                <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"></path></svg>
              </a>
            </div>
          </div>
        </div>
      `
    })
  } else {
    resourcesContainer.innerHTML = `<p class="text-gray-400 font-semibold">No specific resources recommended.</p>`
  }

  // Smooth scroll
  setTimeout(() => {
    section.scrollIntoView({ behavior: 'smooth', block: 'center' })
  }, 100)
}

function downloadReport(format) {
  if (!currentAnalysis) {
    showNotification("Please run analysis first", 'warning')
    return
  }

  // Show loading notification
  showNotification(`Generating ${format.toUpperCase()} report...`, 'info')

  fetch("/api/generate-report", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      analysis: currentAnalysis,
      resume_filename: resumeFilename || "resume",
      format: format,
    }),
  })
    .then((res) => {
      if (!res.ok) {
        throw new Error(`HTTP ${res.status}: ${res.statusText}`)
      }
      return res.blob()
    })
    .then((blob) => {
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement("a")
      a.href = url
      
      // Set appropriate filename with timestamp
      const timestamp = new Date().toISOString().split('T')[0]
      const filename = `ResumeInsight_Report_${timestamp}.${format}`
      a.download = filename
      
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      window.URL.revokeObjectURL(url)
      
      showNotification(`${format.toUpperCase()} report downloaded successfully!`, 'success')
    })
    .catch((err) => {
      console.error('Download error:', err)
      showNotification(`Failed to download ${format.toUpperCase()} report: ${err.message}`, 'error')
    })
}

function clearAll() {
  resumeText = ""
  jobDescriptionText = ""
  resumeFilename = ""
  resumeId = null
  currentAnalysis = null

  document.getElementById("resumeFile").value = ""
  document.getElementById("jobDescription").value = ""
  document.getElementById("resumeStatus").innerHTML = ""
  document.getElementById("jobStatus").innerHTML = ""
  document.getElementById("resultsContainer").classList.add("hidden")
  document.getElementById("loadingContainer").classList.add("hidden")
  const missingJumpEl = document.getElementById("missingSkillsJump")
  if (missingJumpEl) missingJumpEl.classList.add("hidden")

  const btn = document.getElementById("analyzeBtn")
  if (btn) btn.disabled = true
  const enhanceBtn = document.getElementById("enhanceBtn")
  if (enhanceBtn) enhanceBtn.disabled = true
  const coverLetterBtn = document.getElementById("coverLetterBtn")
  if (coverLetterBtn) coverLetterBtn.disabled = true
  const interviewBtn = document.getElementById("interviewBtn")
  if (interviewBtn) interviewBtn.disabled = true
  
  // Reset progress indicators
  updateProgressBar()
  updateCharCount()
}

// Update character count for job description
function updateCharCount() {
  const textarea = document.getElementById("jobDescription")
  const charCountEl = document.getElementById("charCount")
  if (textarea && charCountEl) {
    const count = textarea.value.length
    charCountEl.textContent = `${count.toLocaleString()} characters`
  }
}

// Update progress bar based on files ready
function updateProgressBar() {
  const progressBar = document.getElementById("progressBar")
  const filesReadyEl = document.getElementById("filesReady")
  
  if (progressBar && filesReadyEl) {
    let filesReady = 0
    if (resumeText) filesReady++
    if (jobDescriptionText) filesReady++
    
    const percentage = (filesReady / 2) * 100
    const widthClasses = {
      0: 'w-0',
      50: 'w-1/2',
      100: 'w-full'
    }
    progressBar.className = `bg-green-500 h-2 rounded-full transition-all duration-300 ${widthClasses[percentage] || 'w-0'}`
    filesReadyEl.textContent = `${filesReady}/2`
  }
}

document.addEventListener("click", (event) => {
  const modals = ["enhancedModal", "coverLetterModal", "interviewModal"]
  modals.forEach((modalId) => {
    const modal = document.getElementById(modalId)
    if (modal && event.target === modal) {
      closeModal(modalId)
    }
  })
})
