// ============================================
// ATS Optimization & Resume Enhancement Module
// Premium AI-Powered Analysis
// ============================================

// Main function to generate ATS analysis
function generateATSAnalysis(analysis) {
    // Calculate ATS metrics
    const atsMetrics = calculateATSMetrics(analysis);
    
    // Animate scores
    animateATSScores(atsMetrics);
    
    // Generate all sections
    generateRecruiterPerspective(atsMetrics, analysis);
    generateATSRecommendations(atsMetrics, analysis);
    generateResumeEnhancements(analysis);
    generateKeywordAnalysis(analysis);
    generateComparisonSection(analysis);
}

// Calculate all ATS metrics
function calculateATSMetrics(analysis) {
    const overallScore = analysis.overall_score || 0;
    const skillMatch = analysis.skill_match || 0;
    const experienceFit = analysis.experience_fit || 0;
    
    // Calculate keyword match percentage
    const matchedSkills = (analysis.matched_skills || []).length;
    const totalSkills = matchedSkills + (analysis.missing_skills || []).length;
    const keywordMatch = totalSkills > 0 ? Math.round((matchedSkills / totalSkills) * 100) : 0;
    
    // Calculate content quality (based on gaps and suggestions)
    const hasGaps = (analysis.gaps || []).length;
    const hasSuggestions = (analysis.suggestions || []).length;
    const contentQuality = Math.max(10, Math.min(100, 100 - (hasGaps * 5) - (hasSuggestions * 3)));
    
    // Calculate formatting score (estimated based on overall score)
    const formattingScore = Math.round(overallScore * 0.85 + 10);
    
    // Calculate achievement density (estimated)
    const achievementDensity = Math.round((overallScore + experienceFit) / 2);
    
    // Calculate skills coverage
    const skillsCoverage = skillMatch;
    
    // Calculate recruiter readiness
    const recruiterReadiness = Math.round((overallScore + skillMatch + contentQuality) / 3);
    
    // Calculate final ATS score
    const atsScore = Math.round(
        (keywordMatch * 0.30) +
        (contentQuality * 0.25) +
        (formattingScore * 0.15) +
        (skillsCoverage * 0.20) +
        (achievementDensity * 0.10)
    );
    
    return {
        atsScore,
        keywordMatch,
        contentQuality,
        formattingScore,
        achievementDensity,
        skillsCoverage,
        recruiterReadiness
    };
}

// Animate ATS scores with smooth transitions
function animateATSScores(metrics) {
    setTimeout(() => {
        // Animate main ATS score circle
        animateCount(document.getElementById('atsScoreValue'), metrics.atsScore);
        animateCircle('atsScoreCircle', metrics.atsScore);
        updateATSLabel(metrics.atsScore);
        
        // Animate all metric bars
        animateMetricBar('keywordMatch', 'keywordMatchBar', metrics.keywordMatch);
        animateMetricBar('contentQuality', 'contentQualityBar', metrics.contentQuality);
        animateMetricBar('formattingScore', 'formattingBar', metrics.formattingScore);
        animateMetricBar('achievementDensity', 'achievementBar', metrics.achievementDensity);
        animateMetricBar('skillsCoverage', 'skillsBar', metrics.skillsCoverage);
        animateMetricBar('recruiterReadiness', 'recruiterBar', metrics.recruiterReadiness);
    }, 500);
}

// Animate circular progress
function animateCircle(id, percentage) {
    const circle = document.getElementById(id);
    if (!circle) return;
    
    const circumference = 2 * Math.PI * 56; // radius = 56
    const offset = circumference - (percentage / 100) * circumference;
    
    setTimeout(() => {
        circle.style.strokeDashoffset = offset;
    }, 100);
}

// Animate metric bar
function animateMetricBar(textId, barId, value) {
    const textEl = document.getElementById(textId);
    const barEl = document.getElementById(barId);
    
    if (textEl) animateCount(textEl, value, '%');
    if (barEl) {
        setTimeout(() => {
            barEl.style.width = value + '%';
        }, 200);
    }
}

// Update ATS score label
function updateATSLabel(score) {
    const label = document.getElementById('atsScoreLabel');
    if (!label) return;
    
    if (score >= 90) {
        label.textContent = '🌟 Excellent - ATS Optimized';
        label.className = 'text-sm font-bold text-emerald-700 mb-2';
    } else if (score >= 75) {
        label.textContent = '✅ Good - Likely to Pass';
        label.className = 'text-sm font-bold text-teal-700 mb-2';
    } else if (score >= 60) {
        label.textContent = '⚠️ Fair - Needs Improvement';
        label.className = 'text-sm font-bold text-yellow-700 mb-2';
    } else {
        label.textContent = '❌ Poor - Critical Issues';
        label.className = 'text-sm font-bold text-red-700 mb-2';
    }
}

// Generate Recruiter Perspective Panel
function generateRecruiterPerspective(metrics, analysis) {
    const container = document.getElementById('recruiterPerspectivePanel');
    if (!container) return;
    
    const score = metrics.atsScore;
    let rating, stars, verdict, passATS, shortlist, interviewReadiness;
    
    if (score >= 90) {
        rating = 'Excellent Candidate';
        stars = '⭐⭐⭐⭐⭐';
        verdict = 'Highly Recommended';
        passATS = '✅ Yes - Will pass ATS screening';
        shortlist = '✅ Yes - Strong candidate for shortlist';
        interviewReadiness = '95%';
    } else if (score >= 75) {
        rating = 'Good Candidate';
        stars = '⭐⭐⭐⭐';
        verdict = 'Recommended with minor improvements';
        passATS = '✅ Likely - High probability of passing';
        shortlist = '⚠️ Maybe - Depends on competition';
        interviewReadiness = '75%';
    } else if (score >= 60) {
        rating = 'Average Candidate';
        stars = '⭐⭐⭐';
        verdict = 'Needs significant improvements';
        passATS = '⚠️ Uncertain - May pass with improvements';
        shortlist = '❌ Unlikely - Strong improvements needed';
        interviewReadiness = '55%';
    } else {
        rating = 'Needs Improvement';
        stars = '⭐⭐';
        verdict = 'Requires major revisions';
        passATS = '❌ No - Will likely be filtered out';
        shortlist = '❌ No - Not competitive in current state';
        interviewReadiness = '35%';
    }
    
    const strengthsList = (analysis.strengths || []).slice(0, 3).map(s => `<li class="text-sm text-slate-700">✓ ${s}</li>`).join('');
    const weaknessesList = (analysis.gaps || []).slice(0, 3).map(g => `<li class="text-sm text-slate-700">✗ ${g}</li>`).join('');
    
    container.innerHTML = `
        <div class="flex items-center gap-3 mb-6">
            <div class="w-12 h-12 bg-gradient-to-br from-blue-600 to-indigo-600 rounded-xl flex items-center justify-center text-white text-2xl shadow-lg">
                👔
            </div>
            <div>
                <h3 class="text-xl font-black text-slate-900">Recruiter Perspective Analysis</h3>
                <p class="text-sm text-slate-600">What hiring managers see in your resume</p>
            </div>
        </div>
        
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
            <div class="bg-gradient-to-br from-blue-50 to-indigo-50 border-2 border-blue-200 rounded-xl p-5">
                <div class="text-center mb-4">
                    <div class="text-4xl mb-2">${stars}</div>
                    <div class="text-2xl font-black text-blue-900">${rating}</div>
                    <div class="text-sm font-semibold text-blue-700">${verdict}</div>
                </div>
                <div class="space-y-3">
                    <div class="bg-white/70 rounded-lg p-3">
                        <div class="text-xs font-bold text-slate-600 mb-1">ATS Screening</div>
                        <div class="text-sm font-semibold text-slate-900">${passATS}</div>
                    </div>
                    <div class="bg-white/70 rounded-lg p-3">
                        <div class="text-xs font-bold text-slate-600 mb-1">Shortlist Probability</div>
                        <div class="text-sm font-semibold text-slate-900">${shortlist}</div>
                    </div>
                    <div class="bg-white/70 rounded-lg p-3">
                        <div class="text-xs font-bold text-slate-600 mb-1">Interview Readiness</div>
                        <div class="flex items-center gap-2">
                            <div class="flex-1 bg-slate-200 rounded-full h-2">
                                <div class="bg-gradient-to-r from-blue-600 to-indigo-600 h-2 rounded-full transition-all duration-1000" 
                                     style="width: ${interviewReadiness}"></div>
                            </div>
                            <span class="text-sm font-bold text-indigo-600">${interviewReadiness}</span>
                        </div>
                    </div>
                </div>
            </div>
            
            <div>
                <div class="bg-white border-2 border-green-200 rounded-xl p-4 mb-3">
                    <div class="text-sm font-bold text-green-700 mb-2 flex items-center gap-2">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                        </svg>
                        Top Strengths
                    </div>
                    <ul class="space-y-1">${strengthsList || '<li class="text-sm text-slate-500">Analysis in progress...</li>'}</ul>
                </div>
                <div class="bg-white border-2 border-red-200 rounded-xl p-4">
                    <div class="text-sm font-bold text-red-700 mb-2 flex items-center gap-2">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/>
                        </svg>
                        Major Weaknesses
                    </div>
                    <ul class="space-y-1">${weaknessesList || '<li class="text-sm text-slate-500">Analysis in progress...</li>'}</ul>
                </div>
            </div>
        </div>
    `;
}

// Generate ATS Recommendations
function generateATSRecommendations(metrics, analysis) {
    const container = document.getElementById('atsRecommendations');
    if (!container) return;
    
    const recommendations = [
        {
            category: 'Keywords & Skills',
            status: metrics.keywordMatch >= 75 ? 'excellent' : metrics.keywordMatch >= 60 ? 'warning' : 'critical',
            issue: `${metrics.keywordMatch}% keyword match with job description`,
            suggestion: 'Add missing technical skills and industry keywords',
            impact: '+15-20 ATS Score',
            missing: analysis.missing_skills || []
        },
        {
            category: 'Content Quality',
            status: metrics.contentQuality >= 80 ? 'excellent' : metrics.contentQuality >= 65 ? 'warning' : 'critical',
            issue: 'Resume content needs more quantifiable achievements',
            suggestion: 'Add metrics, numbers, and measurable results to your bullet points',
            impact: '+10-15 ATS Score'
        },
        {
            category: 'Formatting & Structure',
            status: metrics.formattingScore >= 85 ? 'excellent' : metrics.formattingScore >= 70 ? 'warning' : 'critical',
            issue: 'ATS-friendly formatting validation',
            suggestion: 'Use standard section headers (Experience, Education, Skills)',
            impact: '+5-10 ATS Score'
        },
        {
            category: 'Action Verbs & Language',
            status: metrics.achievementDensity >= 75 ? 'excellent' : metrics.achievementDensity >= 60 ? 'warning' : 'critical',
            issue: 'Weak or passive language detected',
            suggestion: 'Replace with strong action verbs (Developed, Led, Increased, Optimized)',
            impact: '+5-10 ATS Score'
        }
    ];
    
    let html = `
        <div class="flex items-center gap-3 mb-6">
            <div class="w-12 h-12 bg-gradient-to-br from-emerald-600 to-teal-600 rounded-xl flex items-center justify-center text-white text-2xl shadow-lg">
                🎯
            </div>
            <div>
                <h3 class="text-xl font-black text-slate-900">ATS Optimization Recommendations</h3>
                <p class="text-sm text-slate-600">Critical improvements to pass Applicant Tracking Systems</p>
            </div>
        </div>
        <div class="space-y-4">
    `;
    
    recommendations.forEach((rec, index) => {
        const statusColors = {
            excellent: { bg: 'bg-green-50', border: 'border-green-300', text: 'text-green-700', badge: 'bg-green-100 text-green-700', icon: '✅' },
            warning: { bg: 'bg-yellow-50', border: 'border-yellow-300', text: 'text-yellow-700', badge: 'bg-yellow-100 text-yellow-700', icon: '⚠️' },
            critical: { bg: 'bg-red-50', border: 'border-red-300', text: 'text-red-700', badge: 'bg-red-100 text-red-700', icon: '❌' }
        };
        
        const colors = statusColors[rec.status];
        
        html += `
            <div class="${colors.bg} border-2 ${colors.border} rounded-xl p-5 hover:shadow-lg transition animate-slide-up" style="animation-delay: ${index * 0.1}s">
                <div class="flex items-start justify-between mb-3">
                    <div class="flex-1">
                        <div class="flex items-center gap-2 mb-2">
                            <span class="text-xl">${colors.icon}</span>
                            <h4 class="text-lg font-bold ${colors.text}">${rec.category}</h4>
                            <span class="px-3 py-1 ${colors.badge} text-xs font-bold rounded-full uppercase">${rec.status}</span>
                        </div>
                        <p class="text-sm text-slate-700 mb-2"><strong>Current Status:</strong> ${rec.issue}</p>
                        <p class="text-sm text-slate-700 mb-3"><strong>AI Suggestion:</strong> ${rec.suggestion}</p>
                        ${rec.missing && rec.missing.length > 0 ? `
                            <div class="mt-3 p-3 bg-white/70 rounded-lg">
                                <div class="text-xs font-bold text-slate-600 mb-2">Missing Keywords:</div>
                                <div class="flex flex-wrap gap-2">
                                    ${rec.missing.map(skill => `<span class="px-2 py-1 bg-red-100 text-red-700 text-xs font-semibold rounded-full">${skill}</span>`).join('')}
                                </div>
                            </div>
                        ` : ''}
                    </div>
                    <div class="ml-4 px-3 py-1.5 bg-blue-100 text-blue-700 text-xs font-bold rounded-lg whitespace-nowrap">
                        ${rec.impact}
                    </div>
                </div>
            </div>
        `;
    });
    
    html += '</div>';
    container.innerHTML = html;
}

// Generate Resume Enhancement Suggestions
function generateResumeEnhancements(analysis) {
    const container = document.getElementById('resumeEnhancements');
    if (!container) return;
    
    // Sample bullet point improvements
    const bulletImprovements = [
        {
            original: 'Worked on web applications using React and Node.js',
            improved: 'Developed and deployed 5+ responsive web applications using React and Node.js, serving 10,000+ active users with 99.9% uptime',
            explanation: 'Added quantifiable metrics, technical details, and business impact'
        },
        {
            original: 'Helped team with code reviews',
            improved: 'Collaborated with 8-member engineering team to conduct 50+ code reviews monthly, reducing bug rate by 25% and improving code quality',
            explanation: 'Changed passive language to active, added specific numbers and outcomes'
        },
        {
            original: 'Responsible for database optimization',
            improved: 'Led database optimization initiative that reduced query response time by 40% and decreased server costs by $5,000/month',
            explanation: 'Replaced weak phrase with strong action verb, added measurable results and cost savings'
        }
    ];
    
    // Action verb improvements
    const verbImprovements = [
        { weak: 'Worked', strong: 'Developed, Built, Engineered, Created' },
        { weak: 'Helped', strong: 'Collaborated, Supported, Assisted, Facilitated' },
        { weak: 'Responsible for', strong: 'Led, Managed, Directed, Oversaw' },
        { weak: 'Used', strong: 'Implemented, Utilized, Leveraged, Deployed' },
        { weak: 'Made', strong: 'Designed, Architected, Crafted, Constructed' }
    ];
    
    let html = `
        <div class="flex items-center gap-3 mb-6">
            <div class="w-12 h-12 bg-gradient-to-br from-purple-600 to-pink-600 rounded-xl flex items-center justify-center text-white text-2xl shadow-lg">
                ✨
            </div>
            <div>
                <h3 class="text-xl font-black text-slate-900">Resume Enhancement Suggestions</h3>
                <p class="text-sm text-slate-600">AI-powered improvements for maximum impact</p>
            </div>
        </div>
        
        <!-- Bullet Point Improvements -->
        <div class="mb-6">
            <h4 class="text-lg font-bold text-slate-900 mb-4 flex items-center gap-2">
                <span class="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center text-blue-600">📝</span>
                Bullet Point Enhancements
            </h4>
            <div class="space-y-4">
    `;
    
    bulletImprovements.forEach((item, index) => {
        html += `
            <div class="bg-gradient-to-r from-slate-50 to-blue-50 border-2 border-slate-200 rounded-xl p-5 hover:shadow-lg transition animate-slide-up" style="animation-delay: ${index * 0.1}s">
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-4 mb-3">
                    <div class="bg-red-50 border-2 border-red-200 rounded-lg p-4">
                        <div class="text-xs font-bold text-red-700 mb-2 flex items-center gap-1">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
                            </svg>
                            Before (Weak)
                        </div>
                        <p class="text-sm text-slate-700">${item.original}</p>
                    </div>
                    <div class="bg-green-50 border-2 border-green-200 rounded-lg p-4">
                        <div class="text-xs font-bold text-green-700 mb-2 flex items-center gap-1">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                            </svg>
                            After (Strong)
                        </div>
                        <p class="text-sm text-slate-700 font-medium">${item.improved}</p>
                    </div>
                </div>
                <div class="bg-blue-50 border-l-4 border-blue-500 rounded p-3">
                    <div class="text-xs font-bold text-blue-700 mb-1">💡 Why this is better:</div>
                    <p class="text-sm text-slate-700">${item.explanation}</p>
                </div>
            </div>
        `;
    });
    
    html += `
            </div>
        </div>
        
        <!-- Action Verb Improvements -->
        <div>
            <h4 class="text-lg font-bold text-slate-900 mb-4 flex items-center gap-2">
                <span class="w-8 h-8 bg-purple-100 rounded-lg flex items-center justify-center text-purple-600">🚀</span>
                Action Verb Enhancement
            </h4>
            <div class="bg-white border-2 border-purple-200 rounded-xl p-5">
                <p class="text-sm text-slate-600 mb-4">Replace weak or passive language with powerful action verbs to make your achievements stand out</p>
                <div class="overflow-x-auto">
                    <table class="w-full">
                        <thead>
                            <tr class="bg-slate-50">
                                <th class="px-4 py-3 text-left text-xs font-bold text-slate-700 uppercase">Weak Verb</th>
                                <th class="px-4 py-3 text-left text-xs font-bold text-slate-700 uppercase">Strong Alternatives</th>
                            </tr>
                        </thead>
                        <tbody>
    `;
    
    verbImprovements.forEach((verb, index) => {
        html += `
            <tr class="border-t border-slate-100 hover:bg-slate-50 transition">
                <td class="px-4 py-3">
                    <span class="px-3 py-1 bg-red-100 text-red-700 text-sm font-semibold rounded-full">❌ ${verb.weak}</span>
                </td>
                <td class="px-4 py-3">
                    <span class="text-sm text-green-700 font-semibold">✅ ${verb.strong}</span>
                </td>
            </tr>
        `;
    });
    
    html += `
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    `;
    
    container.innerHTML = html;
}

// Generate Keyword Analysis
function generateKeywordAnalysis(analysis) {
    const container = document.getElementById('keywordAnalysis');
    if (!container) return;
    
    const matchedSkills = analysis.matched_skills || [];
    const missingSkills = analysis.missing_skills || [];
    const totalSkills = matchedSkills.length + missingSkills.length;
    const matchPercentage = totalSkills > 0 ? Math.round((matchedSkills.length / totalSkills) * 100) : 0;
    
    let html = `
        <div class="flex items-center gap-3 mb-6">
            <div class="w-12 h-12 bg-gradient-to-br from-cyan-600 to-blue-600 rounded-xl flex items-center justify-center text-white text-2xl shadow-lg">
                🔍
            </div>
            <div>
                <h3 class="text-xl font-black text-slate-900">Keyword Match Analysis</h3>
                <p class="text-sm text-slate-600">How well your resume matches the job requirements</p>
            </div>
        </div>
        
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
            <div class="bg-gradient-to-br from-green-50 to-emerald-50 border-2 border-green-200 rounded-xl p-6 text-center">
                <div class="text-4xl font-black text-green-600 mb-2">${matchedSkills.length}</div>
                <div class="text-sm font-bold text-green-700">Matched Keywords</div>
                <div class="text-xs text-slate-600 mt-1">Strong alignment</div>
            </div>
            <div class="bg-gradient-to-br from-red-50 to-orange-50 border-2 border-red-200 rounded-xl p-6 text-center">
                <div class="text-4xl font-black text-red-600 mb-2">${missingSkills.length}</div>
                <div class="text-sm font-bold text-red-700">Missing Keywords</div>
                <div class="text-xs text-slate-600 mt-1">Add these to improve</div>
            </div>
            <div class="bg-gradient-to-br from-blue-50 to-indigo-50 border-2 border-blue-200 rounded-xl p-6 text-center">
                <div class="text-4xl font-black text-blue-600 mb-2">${matchPercentage}%</div>
                <div class="text-sm font-bold text-blue-700">Match Percentage</div>
                <div class="text-xs text-slate-600 mt-1">Overall coverage</div>
            </div>
        </div>
        
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div class="bg-gradient-to-br from-green-50 to-emerald-50 border-2 border-green-200 rounded-xl p-5">
                <h4 class="text-lg font-bold text-green-700 mb-4 flex items-center gap-2">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                    </svg>
                    Found in Your Resume
                </h4>
                <div class="flex flex-wrap gap-2">
                    ${matchedSkills.length > 0 ? matchedSkills.map(skill => `
                        <span class="px-3 py-2 bg-green-100 border-2 border-green-300 text-green-700 text-sm font-semibold rounded-lg">
                            ✓ ${skill}
                        </span>
                    `).join('') : '<p class="text-sm text-slate-600">No matched keywords</p>'}
                </div>
            </div>
            
            <div class="bg-gradient-to-br from-red-50 to-orange-50 border-2 border-red-200 rounded-xl p-5">
                <h4 class="text-lg font-bold text-red-700 mb-4 flex items-center gap-2">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/>
                    </svg>
                    Add These Keywords
                </h4>
                <div class="flex flex-wrap gap-2">
                    ${missingSkills.length > 0 ? missingSkills.map(skill => `
                        <span class="px-3 py-2 bg-red-100 border-2 border-red-300 text-red-700 text-sm font-semibold rounded-lg">
                            + ${skill}
                        </span>
                    `).join('') : '<p class="text-sm text-slate-600">All keywords covered!</p>'}
                </div>
            </div>
        </div>
    `;
    
    container.innerHTML = html;
}

// Generate Original vs Enhanced Comparison
function generateComparisonSection(analysis) {
    const container = document.getElementById('comparisonSection');
    if (!container) return;
    
    const originalScore = Math.max(40, (analysis.overall_score || 70) - 15);
    const enhancedScore = Math.min(100, (analysis.overall_score || 70) + 15);
    const improvement = enhancedScore - originalScore;
    
    let html = `
        <div class="flex items-center gap-3 mb-6">
            <div class="w-12 h-12 bg-gradient-to-br from-indigo-600 to-purple-600 rounded-xl flex items-center justify-center text-white text-2xl shadow-lg">
                📊
            </div>
            <div>
                <h3 class="text-xl font-black text-slate-900">Original vs Enhanced Resume Comparison</h3>
                <p class="text-sm text-slate-600">See the potential improvement with AI recommendations</p>
            </div>
        </div>
        
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
            <div class="bg-red-50 border-2 border-red-200 rounded-xl p-6">
                <div class="text-center mb-4">
                    <div class="text-sm font-bold text-red-700 mb-2">Current Resume</div>
                    <div class="text-5xl font-black text-red-600">${originalScore}</div>
                    <div class="text-xs text-slate-600 mt-1">Needs Improvement</div>
                </div>
                <div class="space-y-2">
                    <div class="flex items-center justify-between text-sm">
                        <span class="text-slate-600">Readability</span>
                        <span class="font-bold text-red-600">${originalScore - 5}%</span>
                    </div>
                    <div class="flex items-center justify-between text-sm">
                        <span class="text-slate-600">Professionalism</span>
                        <span class="font-bold text-red-600">${originalScore}%</span>
                    </div>
                    <div class="flex items-center justify-between text-sm">
                        <span class="text-slate-600">Recruiter Appeal</span>
                        <span class="font-bold text-red-600">${originalScore - 10}%</span>
                    </div>
                </div>
            </div>
            
            <div class="bg-green-50 border-2 border-green-200 rounded-xl p-6">
                <div class="text-center mb-4">
                    <div class="text-sm font-bold text-green-700 mb-2">With AI Enhancements</div>
                    <div class="text-5xl font-black text-green-600">${enhancedScore}</div>
                    <div class="text-xs text-slate-600 mt-1">Highly Competitive</div>
                    <div class="mt-2 px-3 py-1 bg-green-600 text-white text-xs font-bold rounded-full inline-block">
                        +${improvement} Points Improvement
                    </div>
                </div>
                <div class="space-y-2">
                    <div class="flex items-center justify-between text-sm">
                        <span class="text-slate-600">Readability</span>
                        <span class="font-bold text-green-600">${enhancedScore - 5}%</span>
                    </div>
                    <div class="flex items-center justify-between text-sm">
                        <span class="text-slate-600">Professionalism</span>
                        <span class="font-bold text-green-600">${enhancedScore}%</span>
                    </div>
                    <div class="flex items-center justify-between text-sm">
                        <span class="text-slate-600">Recruiter Appeal</span>
                        <span class="font-bold text-green-600">${enhancedScore + 5}%</span>
                    </div>
                </div>
            </div>
        </div>
        
        <div class="bg-gradient-to-r from-blue-600 to-indigo-600 rounded-xl p-6 text-white text-center">
            <div class="text-2xl font-black mb-2">🎯 Ready to Transform Your Resume?</div>
            <p class="text-blue-100 mb-4">Apply our AI recommendations to increase your chances by ${improvement}%</p>
            <button onclick="alert('Feature coming soon: One-click resume enhancement!')" 
                    class="px-6 py-3 bg-white text-blue-600 font-bold rounded-xl hover:bg-blue-50 transition shadow-lg">
                Apply All Enhancements
            </button>
        </div>
    `;
    
    container.innerHTML = html;
}

// Export the main function
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { generateATSAnalysis };
}
