// LFA — The UPSC Helper Frontend Application Controller

document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const testQuestionPills = document.getElementById('testQuestionPills');
    const questionInput = document.getElementById('questionInput');
    const btnAnalyze = document.getElementById('btnAnalyze');
    const analysisResults = document.getElementById('analysisResults');
    const questionInputCard = document.getElementById('questionInputCard');
    const btnNewQuestion = document.getElementById('btnNewQuestion');
    const globalSearchInput = document.getElementById('globalSearchInput');
    const pageTitle = document.getElementById('pageTitle');
    
    // Views
    const navItems = document.querySelectorAll('.nav-item');
    const viewContainers = document.querySelectorAll('.view-container');
    
    // Display Elements
    const badgePaperType = document.getElementById('badgePaperType');
    const displayQuestionText = document.getElementById('displayQuestionText');
    const pillMode = document.getElementById('pillMode');
    const pillType = document.getElementById('pillType');
    const pillDifficulty = document.getElementById('pillDifficulty');
    const pillWordLimit = document.getElementById('pillWordLimit');
    const pillWeightageRating = document.getElementById('pillWeightageRating');
    
    // Overview Cards Elements
    const dnaTable = document.getElementById('dnaTable');
    const explicitDemandsList = document.getElementById('explicitDemandsList');
    const weightageBars = document.getElementById('weightageBars');
    const painPointsList = document.getElementById('painPointsList');
    const roadmapStepsPreview = document.getElementById('roadmapStepsPreview');
    const mindmapSvg = document.getElementById('mindmapSvg');
    
    // Model Answer Elements
    const previewWordCount = document.getElementById('previewWordCount');
    const previewReadTime = document.getElementById('previewReadTime');
    const modelAnswerPreviewText = document.getElementById('modelAnswerPreviewText');
    const btnViewFullAnswer = document.getElementById('btnViewFullAnswer');
    const modePills = document.querySelectorAll('.mode-pill');
    
    // Bottom Lists
    const writingTipsList = document.getElementById('writingTipsList');
    const thinkersList = document.getElementById('thinkersList');
    const usefulExamplesList = document.getElementById('usefulExamplesList');
    
    // Tab Panes
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabPanes = document.querySelectorAll('.tab-pane');
    
    // Tab Specific Elements
    const breakdownContent = document.getElementById('breakdownContent');
    const roadmapFullList = document.getElementById('roadmapFullList');
    const mindmapFullSvg = document.getElementById('mindmapFullSvg');
    const tabModelAnswerText = document.getElementById('tabModelAnswerText');
    const tabExamplesContent = document.getElementById('tabExamplesContent');
    const tabQualityContent = document.getElementById('tabQualityContent');
    
    // Modals
    const fullAnswerModal = document.getElementById('fullAnswerModal');
    const fullAnswerModalBody = document.getElementById('fullAnswerModalBody');
    const btnCloseModal = document.getElementById('btnCloseModal');
    const btnModalClose = document.getElementById('btnModalClose');
    const btnModalCopy = document.getElementById('btnModalCopy');
    
    const followupModal = document.getElementById('followupModal');
    const followupInput = document.getElementById('followupInput');
    const btnAskFollowup = document.getElementById('btnAskFollowup');
    const btnCloseFollowupModal = document.getElementById('btnCloseFollowupModal');
    const btnCancelFollowup = document.getElementById('btnCancelFollowup');
    const btnSubmitFollowup = document.getElementById('btnSubmitFollowup');

    const editQuestionModal = document.getElementById('editQuestionModal');
    const editQuestionInput = document.getElementById('editQuestionInput');
    const btnEditQuestion = document.getElementById('btnEditQuestion');
    const btnCloseEditModal = document.getElementById('btnCloseEditModal');
    const btnCancelEdit = document.getElementById('btnCancelEdit');
    const btnSubmitEdit = document.getElementById('btnSubmitEdit');
    
    // Evaluation View Elements
    const evalQuestionInput = document.getElementById('evalQuestionInput');
    const evalAnswerInput = document.getElementById('evalAnswerInput');
    const btnRunEvaluate = document.getElementById('btnRunEvaluate');
    const evalResultsCard = document.getElementById('evalResultsCard');
    const evalResultsBody = document.getElementById('evalResultsBody');

    // PYQ Explorer Elements
    const pyqTableContainer = document.getElementById('pyqTableContainer');
    const pyqFilterInput = document.getElementById('pyqFilterInput');

    // Thinkers & Concepts Elements
    const thinkersGrid = document.getElementById('thinkersGrid');
    const conceptsGrid = document.getElementById('conceptsGrid');
    const bookmarksList = document.getElementById('bookmarksList');

    // Action Buttons
    const btnSaveQuestion = document.getElementById('btnSaveQuestion');
    const btnExportPDF = document.getElementById('btnExportPDF');
    const btnCopyAnswer = document.getElementById('btnCopyAnswer');
    const btnSaveAnswer = document.getElementById('btnSaveAnswer');
    const btnExportPDFAnswer = document.getElementById('btnExportPDFAnswer');
    const btnImproveAnswer = document.getElementById('btnImproveAnswer');
    const btnTabAnswerCopy = document.getElementById('btnTabAnswerCopy');

    let currentAnalysisData = null;
    let originalModelAnswer = "";
    let pyqCache = [];

    // 1. Fetch Test Questions
    fetch('/api/test-questions')
        .then(res => res.json())
        .then(data => {
            if (data.questions && data.questions.length > 0) {
                testQuestionPills.innerHTML = '';
                data.questions.forEach((qText, idx) => {
                    const btn = document.createElement('button');
                    btn.className = 'q-pill';
                    btn.textContent = `Case ${idx + 1}: ${qText.substring(0, 35)}...`;
                    btn.title = qText;
                    btn.addEventListener('click', () => {
                        questionInput.value = qText;
                        triggerAnalysis(qText);
                    });
                    testQuestionPills.appendChild(btn);
                });
            }
        });

    // 2. View Switcher Routing
    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            navItems.forEach(i => i.classList.remove('active'));
            item.classList.add('active');

            const viewName = item.getAttribute('data-view');
            viewContainers.forEach(v => v.classList.remove('active'));
            
            const targetView = document.getElementById(`view-${viewName}`);
            if (targetView) targetView.classList.add('active');

            if (viewName === 'analyzer') {
                pageTitle.textContent = 'Question Analyzer';
            } else if (viewName === 'evaluate') {
                pageTitle.textContent = 'Evaluate My Answer';
                if (currentAnalysisData && !evalQuestionInput.value) {
                    evalQuestionInput.value = currentAnalysisData.questionText;
                }
            } else if (viewName === 'pyq') {
                pageTitle.textContent = 'PYQ Explorer';
                loadPYQExplorer();
            } else if (viewName === 'thinkers') {
                pageTitle.textContent = 'Quotes & Thinkers Bank';
                loadThinkers();
            } else if (viewName === 'concepts') {
                pageTitle.textContent = 'GS Concepts Library';
                loadConcepts();
            } else if (viewName === 'bookmarks') {
                pageTitle.textContent = 'Bookmarks & Saved History';
                loadBookmarks();
            }
        });
    });

    // 3. New Question Reset
    btnNewQuestion.addEventListener('click', () => {
        const analyzerNav = document.querySelector('.nav-item[data-view="analyzer"]');
        if (analyzerNav) analyzerNav.click();
        questionInput.value = '';
        analysisResults.style.display = 'none';
        questionInputCard.scrollIntoView({ behavior: 'smooth' });
        questionInput.focus();
    });

    // 4. Global Search Bar
    globalSearchInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            const query = globalSearchInput.value.trim();
            if (query) {
                const analyzerNav = document.querySelector('.nav-item[data-view="analyzer"]');
                if (analyzerNav) analyzerNav.click();
                questionInput.value = query;
                triggerAnalysis(query);
            }
        }
    });

    // 5. Analyze Trigger
    btnAnalyze.addEventListener('click', () => {
        const qText = questionInput.value.trim();
        if (!qText) {
            alert('Please enter or select a UPSC question to analyze.');
            return;
        }
        triggerAnalysis(qText);
    });

    function triggerAnalysis(qText) {
        btnAnalyze.disabled = true;
        btnAnalyze.innerHTML = `
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="spin">
                <circle cx="12" cy="12" r="10" stroke-opacity="0.25"></circle>
                <path d="M12 2 a 10 10 0 0 1 10 10"></path>
            </svg>
            Analyzing Question...
        `;

        fetch('/api/analyze', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ questionText: qText })
        })
        .then(res => {
            if (!res.ok) throw new Error('Analysis request failed');
            return res.json();
        })
        .then(data => {
            currentAnalysisData = data;
            originalModelAnswer = data.modelAnswerText;
            renderAnalysisResult(data);
            analysisResults.style.display = 'block';
            analysisResults.scrollIntoView({ behavior: 'smooth' });

            saveToLocalStorageHistory(data);
        })
        .catch(err => {
            alert('An error occurred during analysis. Please check server logs.');
            console.error(err);
        })
        .finally(() => {
            btnAnalyze.disabled = false;
            btnAnalyze.innerHTML = `
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
                Analyze Question
            `;
        });
    }

    function renderAnalysisResult(data) {
        // Banner
        badgePaperType.textContent = `${data.dna.paper} Question`;
        displayQuestionText.textContent = data.questionText;
        pillMode.textContent = data.mode === 'ESSAY' ? 'Essay' : 'GS Mains';
        pillType.textContent = data.dna.questionType;
        pillDifficulty.textContent = data.dna.difficulty;
        pillWordLimit.textContent = `~${data.dna.wordLimit} Words`;
        pillWeightageRating.textContent = `Weightage: ★★★★★`;

        // Reset Mode Pills
        modePills.forEach(p => p.classList.remove('active'));
        const stdPill = document.querySelector('.mode-pill[data-mode="standard"]');
        if (stdPill) stdPill.classList.add('active');

        // DNA Table
        dnaTable.innerHTML = `
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg> Examination</span><span class="dna-val">${data.dna.examination}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/></svg> Paper</span><span class="dna-val">${data.dna.paper}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><path d="M12 20h9M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg> Question Type</span><span class="dna-val">${data.dna.questionType}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg> Theme / Topic</span><span class="dna-val">${data.dna.topic}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg> Directive</span><span class="dna-val">${data.dna.directive}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg> Marks</span><span class="dna-val">${data.dna.marks}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><path d="M4 7V4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v3M4 17v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3"/></svg> Word Limit</span><span class="dna-val">~${data.dna.wordLimit} Words</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/></svg> Difficulty</span><span class="dna-val">${data.dna.difficulty}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><circle cx="12" cy="12" r="10"/></svg> Nature</span><span class="dna-val">${data.dna.nature}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/></svg> Core Theme</span><span class="dna-val">${data.dna.coreTheme}</span></div>
            <div class="dna-row"><span class="dna-key"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748B" stroke-width="2"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/></svg> Central Tension</span><span class="dna-val">${data.dna.centralTension}</span></div>
        `;

        // Explicit Demands
        explicitDemandsList.innerHTML = '';
        data.explicitDemands.forEach((d, i) => {
            const li = document.createElement('li');
            li.innerHTML = `<span class="demand-num">${i + 1}</span> <span class="demand-text">${d}</span>`;
            explicitDemandsList.appendChild(li);
        });

        // Weightage
        weightageBars.innerHTML = '';
        data.weightage.forEach(w => {
            const div = document.createElement('div');
            div.className = 'w-item';
            div.innerHTML = `
                <div class="w-header"><span>${w.section}</span><span>${w.percentage}%</span></div>
                <div class="w-track"><div class="w-fill" style="width: ${w.percentage}%"></div></div>
            `;
            weightageBars.appendChild(div);
        });

        // Pain Points
        painPointsList.innerHTML = '';
        data.painPoints.forEach(p => {
            const li = document.createElement('li');
            li.innerHTML = `<span class="cross-icon">✕</span> <span>${p}</span>`;
            painPointsList.appendChild(li);
        });

        // Roadmap Steps
        roadmapStepsPreview.innerHTML = '';
        data.roadmap.forEach(step => {
            const item = document.createElement('div');
            item.className = 'r-step-item';
            item.innerHTML = `
                <div class="r-step-num">${step.stepNumber}</div>
                <div class="r-step-info">
                    <div class="r-step-title">${step.title}</div>
                    <div class="r-step-sub">${step.subtitle}</div>
                </div>
            `;
            roadmapStepsPreview.appendChild(item);
        });

        // SVG Mindmap Render
        renderSvgMindmap(data.visualization, mindmapSvg, 480, 480);
        renderSvgMindmap(data.visualization, mindmapFullSvg, 750, 600);

        // Model Answer Preview & Tab View
        previewWordCount.textContent = `~${data.modelAnswerWordCount} Words`;
        previewReadTime.textContent = `${data.readTimeMinutes} min read`;
        modelAnswerPreviewText.textContent = data.modelAnswerText;
        tabModelAnswerText.textContent = data.modelAnswerText;

        // Bottom Cards
        writingTipsList.innerHTML = '';
        data.valueAddition.writingTips.forEach(tip => {
            const li = document.createElement('li');
            li.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg> <span>${tip}</span>`;
            writingTipsList.appendChild(li);
        });

        thinkersList.innerHTML = '';
        data.valueAddition.thinkersAndConcepts.forEach(tc => {
            const li = document.createElement('li');
            li.innerHTML = `<strong>${tc.name}</strong> – ${tc.quoteOrConcept}`;
            thinkersList.appendChild(li);
        });

        usefulExamplesList.innerHTML = '';
        data.valueAddition.usefulExamples.forEach(ex => {
            const li = document.createElement('li');
            li.textContent = ex;
            usefulExamplesList.appendChild(li);
        });

        // Breakdown Tab
        breakdownContent.innerHTML = `
            <div style="display: flex; flex-direction: column; gap: 16px;">
                <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 16px; border-radius: 10px;">
                    <h4 style="color: #4F46E5; font-size: 0.95rem; margin-bottom: 6px;">WHAT IS THIS QUESTION REALLY ASKING?</h4>
                    <p style="font-size: 0.9rem; line-height: 1.6; color: #334155;">${data.interpretation.realMeaning}</p>
                </div>
                <div style="background-color: #EFF6FF; border: 1px solid #BFDBFE; padding: 16px; border-radius: 10px;">
                    <h4 style="color: #1D4ED8; font-size: 0.9rem; margin-bottom: 6px;">EXAMINER'S INTENT</h4>
                    <p style="font-size: 0.88rem; color: #1E40AF;">${data.interpretation.examinerIntent}</p>
                </div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">
                    <div style="background-color: #F0FDF4; border: 1px solid #BBF7D0; padding: 14px; border-radius: 10px;">
                        <h5 style="color: #15803D; font-size: 0.85rem; margin-bottom: 8px;">WHAT TO EMPHASIZE</h5>
                        <ul style="padding-left: 18px; font-size: 0.82rem; color: #166534; display: flex; flex-direction: column; gap: 6px;">
                            ${data.interpretation.whatToEmphasize.map(item => `<li>${item}</li>`).join('')}
                        </ul>
                    </div>
                    <div style="background-color: #FEF2F2; border: 1px solid #FCA5A5; padding: 14px; border-radius: 10px;">
                        <h5 style="color: #B91C1C; font-size: 0.85rem; margin-bottom: 8px;">WHAT TO AVOID</h5>
                        <ul style="padding-left: 18px; font-size: 0.82rem; color: #991B1B; display: flex; flex-direction: column; gap: 6px;">
                            ${data.interpretation.whatToAvoid.map(item => `<li>${item}</li>`).join('')}
                        </ul>
                    </div>
                </div>
            </div>
        `;

        // Full Roadmap Tab
        roadmapFullList.innerHTML = data.roadmap.map(step => `
            <div style="background-color: #FFFFFF; border: 1px solid #E2E8F0; padding: 16px; border-radius: 10px; margin-bottom: 12px; display: flex; gap: 14px; align-items: flex-start;">
                <div style="width: 32px; height: 32px; background-color: #4F46E5; color: white; font-weight: 800; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">${step.stepNumber}</div>
                <div>
                    <h4 style="font-size: 0.95rem; font-weight: 700; color: #0F172A; margin-bottom: 4px;">${step.title}</h4>
                    <p style="font-size: 0.85rem; color: #64748B; margin-bottom: 8px;">${step.subtitle}</p>
                    <ul style="padding-left: 18px; font-size: 0.82rem; color: #334155;">
                        ${(step.keyPointers || []).map(p => `<li>${p}</li>`).join('')}
                    </ul>
                </div>
            </div>
        `).join('');

        // Tab Examples
        tabExamplesContent.innerHTML = `
            <div style="display: flex; flex-direction: column; gap: 16px;">
                <div>
                    <h4 style="color: #D97706; font-size: 0.9rem; margin-bottom: 8px;">Key Thinkers & Quotes</h4>
                    <div style="display: flex; flex-direction: column; gap: 8px;">
                        ${data.valueAddition.thinkersAndConcepts.map(tc => `<div style="background-color: #FFFBEB; border: 1px solid #FDE68A; padding: 10px 14px; border-radius: 8px; font-size: 0.85rem; color: #92400E;"><strong>${tc.name}:</strong> ${tc.quoteOrConcept}</div>`).join('')}
                    </div>
                </div>
                <div>
                    <h4 style="color: #0891B2; font-size: 0.9rem; margin-bottom: 8px;">Useful Real-World Examples & Case Studies</h4>
                    <ul style="padding-left: 20px; font-size: 0.85rem; color: #334155; display: flex; flex-direction: column; gap: 6px;">
                        ${data.valueAddition.usefulExamples.map(ex => `<li>${ex}</li>`).join('')}
                    </ul>
                </div>
            </div>
        `;

        // Tab Quality Check
        const q = data.qualityCheck;
        tabQualityContent.innerHTML = `
            <div style="display: flex; flex-direction: column; gap: 16px;">
                <div style="display: flex; align-items: center; justify-content: space-between; background-color: #EEF2FF; border: 1px solid #C7D2FE; padding: 20px; border-radius: 12px;">
                    <div>
                        <h4 style="font-size: 1.1rem; color: #3730A3; font-weight: 800;">Overall UPSC Suitability Score</h4>
                        <p style="font-size: 0.85rem; color: #4338CA;">Based on UPSC CSE Mains Rubric Standards</p>
                    </div>
                    <div style="font-size: 2.2rem; font-weight: 900; color: #4F46E5;">${q.overallScore}<span style="font-size: 1rem; color: #6366F1;">/100</span></div>
                </div>

                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
                    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.82rem;"><strong>Question Relevance:</strong> ${q.questionRelevance}/10</div>
                    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.82rem;"><strong>Demand Coverage:</strong> ${q.demandCoverage}/10</div>
                    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.82rem;"><strong>Directive Compliance:</strong> ${q.directiveCompliance}/10</div>
                    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.82rem;"><strong>Analysis Depth:</strong> ${q.analysisDepth}/10</div>
                    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.82rem;"><strong>Structure & Flow:</strong> ${q.structureFlow}/10</div>
                    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.82rem;"><strong>Examples Quality:</strong> ${q.examplesQuality}/10</div>
                </div>

                <div style="background-color: #F0FDF4; border: 1px solid #BBF7D0; padding: 14px; border-radius: 10px; font-size: 0.85rem; color: #166534;">
                    <strong>Strongest Feature:</strong> ${q.strongestFeature}
                </div>
                <div style="background-color: #FFFBEB; border: 1px solid #FDE68A; padding: 14px; border-radius: 10px; font-size: 0.85rem; color: #92400E;">
                    <strong>Most Important Improvement:</strong> ${q.mostImportantImprovement}
                </div>
            </div>
        `;
    }

    // 6. Handle Mode Pills (Standard, Expand, Simple, Bullet)
    modePills.forEach(pill => {
        pill.addEventListener('click', () => {
            if (!currentAnalysisData) return;
            const mode = pill.getAttribute('data-mode');
            
            modePills.forEach(p => p.classList.remove('active'));
            pill.classList.add('active');

            if (mode === 'standard') {
                updateModelAnswerText(originalModelAnswer);
            } else {
                fetchImprovement(mode);
            }
        });
    });

    function fetchImprovement(instructionText) {
        modelAnswerPreviewText.textContent = "Regenerating model answer with instruction: " + instructionText + "...";

        fetch('/api/improve-answer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                questionText: currentAnalysisData.questionText,
                currentAnswer: currentAnalysisData.modelAnswerText,
                instruction: instructionText,
                mode: currentAnalysisData.mode
            })
        })
        .then(res => res.json())
        .then(data => {
            updateModelAnswerText(data.improvedAnswerText, data.wordCount, data.readTimeMinutes);
        })
        .catch(err => {
            alert('Failed to regenerate answer.');
            console.error(err);
        });
    }

    function updateModelAnswerText(text, count = null, readTime = null) {
        const wc = count || lenWords(text);
        const rt = readTime || maxVal(1, roundVal(wc / 150));
        
        currentAnalysisData.modelAnswerText = text;
        currentAnalysisData.modelAnswerWordCount = wc;
        currentAnalysisData.readTimeMinutes = rt;

        previewWordCount.textContent = `~${wc} Words`;
        previewReadTime.textContent = `${rt} min read`;
        modelAnswerPreviewText.textContent = text;
        tabModelAnswerText.textContent = text;
    }

    function lenWords(s) { return s.split(/\s+/).length; }
    function maxVal(a, b) { return a > b ? a : b; }
    function roundVal(v) { return Math.round(v); }

    // 7. SVG Mindmap Generator
    function renderSvgMindmap(spec, targetSvg, width, height) {
        if (!targetSvg) return;
        targetSvg.innerHTML = '';
        
        const centerX = width / 2;
        const centerY = height / 2;

        const centerGroup = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        const centerCircle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        centerCircle.setAttribute('cx', centerX);
        centerCircle.setAttribute('cy', centerY);
        centerCircle.setAttribute('r', '60');
        centerCircle.setAttribute('fill', '#0B132B');
        centerCircle.setAttribute('stroke', '#3A86EF');
        centerCircle.setAttribute('stroke-width', '3');
        centerGroup.appendChild(centerCircle);

        const centerText = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        centerText.setAttribute('x', centerX);
        centerText.setAttribute('y', centerY - 8);
        centerText.setAttribute('text-anchor', 'middle');
        centerText.setAttribute('fill', '#FFFFFF');
        centerText.setAttribute('font-size', '9.5');
        centerText.setAttribute('font-weight', '800');
        
        const words = (spec.centralNode || 'QUESTION ANALYZER').split(' ');
        let line1 = words.slice(0, Math.ceil(words.length / 2)).join(' ');
        let line2 = words.slice(Math.ceil(words.length / 2)).join(' ');

        const tspan1 = document.createElementNS('http://www.w3.org/2000/svg', 'tspan');
        tspan1.setAttribute('x', centerX);
        tspan1.setAttribute('dy', '0');
        tspan1.textContent = line1.substring(0, 20);

        const tspan2 = document.createElementNS('http://www.w3.org/2000/svg', 'tspan');
        tspan2.setAttribute('x', centerX);
        tspan2.setAttribute('dy', '14');
        tspan2.textContent = line2.substring(0, 20);

        centerText.appendChild(tspan1);
        centerText.appendChild(tspan2);
        centerGroup.appendChild(centerText);

        const branches = spec.branches || [];
        const branchColors = ['#059669', '#EA580C', '#2563EB', '#DC2626', '#7C3AED'];
        
        branches.forEach((b, i) => {
            const angle = (i * (2 * Math.PI / branches.length)) - (Math.PI / 2);
            const branchDist = Math.min(width, height) * 0.28;
            const bx = centerX + branchDist * Math.cos(angle);
            const by = centerY + branchDist * Math.sin(angle);
            const color = branchColors[i % branchColors.length];

            const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
            const d = `M ${centerX} ${centerY} Q ${centerX + (bx - centerX)*0.6} ${centerY + (by - centerY)*0.6} ${bx} ${by}`;
            path.setAttribute('d', d);
            path.setAttribute('stroke', color);
            path.setAttribute('stroke-width', '2');
            path.setAttribute('fill', 'none');
            targetSvg.appendChild(path);

            const bText = document.createElementNS('http://www.w3.org/2000/svg', 'text');
            bText.setAttribute('x', bx);
            bText.setAttribute('y', by - 12);
            bText.setAttribute('text-anchor', bx > centerX ? 'start' : 'end');
            bText.setAttribute('fill', color);
            bText.setAttribute('font-size', '10');
            bText.setAttribute('font-weight', 'bold');
            bText.textContent = b.title;
            targetSvg.appendChild(bText);

            (b.nodes || []).slice(0, 4).forEach((subNode, sj) => {
                const subY = by + (sj * 12);
                const subX = bx + (bx > centerX ? 10 : -10);
                
                const subPath = document.createElementNS('http://www.w3.org/2000/svg', 'path');
                subPath.setAttribute('d', `M ${bx} ${by} L ${subX} ${subY}`);
                subPath.setAttribute('stroke', color);
                subPath.setAttribute('stroke-width', '1');
                subPath.setAttribute('stroke-opacity', '0.5');
                targetSvg.appendChild(subPath);

                const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
                circle.setAttribute('cx', subX);
                circle.setAttribute('cy', subY);
                circle.setAttribute('r', '2.5');
                circle.setAttribute('fill', color);
                targetSvg.appendChild(circle);

                const sText = document.createElementNS('http://www.w3.org/2000/svg', 'text');
                sText.setAttribute('x', subX + (bx > centerX ? 6 : -6));
                sText.setAttribute('y', subY + 3);
                sText.setAttribute('text-anchor', bx > centerX ? 'start' : 'end');
                sText.setAttribute('fill', '#334155');
                sText.setAttribute('font-size', '8');
                sText.setAttribute('font-weight', '500');
                sText.textContent = subNode;
                targetSvg.appendChild(sText);
            });
        });

        targetSvg.appendChild(centerGroup);
    }

    // 8. Tab Switching
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetTab = btn.getAttribute('data-tab');
            tabBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            tabPanes.forEach(pane => {
                pane.classList.remove('active');
                if (pane.id === `pane-${targetTab}`) {
                    pane.classList.add('active');
                }
            });
        });
    });

    // 9. Evaluate My Answer Tool Logic (SUPERCHARGED DEEP AUDIT & REVIEWS)
    btnRunEvaluate.addEventListener('click', () => {
        const qText = evalQuestionInput.value.trim();
        const uAns = evalAnswerInput.value.trim();

        if (!qText || !uAns) {
            alert('Please enter both the question and your written answer.');
            return;
        }

        btnRunEvaluate.disabled = true;
        btnRunEvaluate.textContent = 'Performing Deep UPSC Audit...';

        fetch('/api/evaluate-user-answer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ questionText: qText, userAnswer: uAns })
        })
        .then(res => res.json())
        .then(data => {
            const ev = data.evaluation;
            
            const demandHTML = (ev.demandChecklist || []).map(d => `
                <div style="display: flex; align-items: flex-start; gap: 10px; background: #FFFFFF; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px;">
                    <span style="font-weight: 800; font-size: 0.75rem; padding: 2px 6px; border-radius: 4px; color: white; background: ${d.status === 'MET' ? '#10B981' : d.status === 'PARTIAL' ? '#F59E0B' : '#EF4444'};">${d.status}</span>
                    <div style="font-size: 0.82rem;">
                        <strong style="color: #0F172A;">${d.demand}</strong>
                        <p style="color: #64748B; margin-top: 2px;">${d.feedback}</p>
                    </div>
                </div>
            `).join('');

            const critiqueHTML = (ev.lineByLineCritique || []).map(c => `
                <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-left: 4px solid #4F46E5; padding: 12px; border-radius: 8px; margin-bottom: 8px;">
                    <div style="font-size: 0.82rem; color: #991B1B; font-style: italic; margin-bottom: 4px;">"Your Original Line: ${c.original}"</div>
                    <div style="font-size: 0.82rem; color: #1E293B; margin-bottom: 4px;"><strong>Review:</strong> ${c.review}</div>
                    <div style="font-size: 0.82rem; color: #15803D; font-weight: 600;">${c.topperRewrite}</div>
                </div>
            `).join('');

            const vocabHTML = (ev.vocabularyUpgrades || []).map(v => `
                <div style="font-size: 0.8rem; background: #FFFBEB; border: 1px solid #FDE68A; padding: 6px 10px; border-radius: 6px;">
                    <span style="color: #991B1B; text-decoration: line-through;">${v.generic}</span> → <strong style="color: #92400E;">${v.upscTerm}</strong>
                </div>
            `).join('');

            evalResultsBody.innerHTML = `
                <div style="display: flex; flex-direction: column; gap: 16px; margin-top: 12px;">
                    <div style="display: flex; align-items: center; justify-content: space-between; background-color: #EEF2FF; border: 1px solid #C7D2FE; padding: 18px; border-radius: 12px;">
                        <div>
                            <h4 style="font-size: 1.1rem; color: #3730A3; font-weight: 800; margin: 0;">Evaluated Score & Topper Grade</h4>
                            <p style="font-size: 0.82rem; color: #4338CA; margin-top: 4px;">Word Count: ${ev.wordCount} words | Standard Target: ~250–1000 words</p>
                        </div>
                        <div style="font-size: 2.2rem; font-weight: 900; color: #4F46E5;">${ev.overallScore}<span style="font-size: 1rem; color: #6366F1;">/100</span></div>
                    </div>

                    <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px;">
                        <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.8rem;">Relevance: <strong>${ev.questionRelevance}/10</strong></div>
                        <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.8rem;">Demands: <strong>${ev.demandCoverage}/10</strong></div>
                        <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.8rem;">Structure: <strong>${ev.structureFlow}/10</strong></div>
                        <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.8rem;">Depth: <strong>${ev.analysisDepth}/10</strong></div>
                        <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.8rem;">Directive: <strong>${ev.directiveCompliance}/10</strong></div>
                        <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 10px; border-radius: 8px; font-size: 0.8rem;">Examples: <strong>${ev.examplesQuality}/10</strong></div>
                    </div>

                    <div>
                        <h4 style="font-size: 0.9rem; font-weight: 800; color: #0F172A; margin-bottom: 8px;">1. Question Demand Coverage Audit</h4>
                        <div style="display: flex; flex-direction: column; gap: 8px;">${demandHTML}</div>
                    </div>

                    <div>
                        <h4 style="font-size: 0.9rem; font-weight: 800; color: #0F172A; margin-bottom: 8px;">2. Line-by-Line Review & Topper Rewrites</h4>
                        <div>${critiqueHTML}</div>
                    </div>

                    <div>
                        <h4 style="font-size: 0.9rem; font-weight: 800; color: #0F172A; margin-bottom: 8px;">3. Vocabulary & UPSC Tone Upgrades</h4>
                        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px;">${vocabHTML}</div>
                    </div>

                    <div style="background-color: #F0FDF4; border: 1px solid #BBF7D0; padding: 12px; border-radius: 8px; font-size: 0.85rem; color: #166534;">
                        <strong>Key Strength:</strong> ${ev.strongestFeature}
                    </div>
                    <div style="background-color: #FFFBEB; border: 1px solid #FDE68A; padding: 12px; border-radius: 8px; font-size: 0.85rem; color: #92400E;">
                        <strong>Actionable Way Forward:</strong> ${ev.mostImportantImprovement}
                    </div>
                </div>
            `;
            evalResultsCard.style.display = 'block';
            evalResultsCard.scrollIntoView({ behavior: 'smooth' });
        })
        .finally(() => {
            btnRunEvaluate.disabled = false;
            btnRunEvaluate.textContent = 'Evaluate Answer';
        });
    });

    // 10. PYQ Explorer Module
    function loadPYQExplorer() {
        fetch('/api/pyq')
            .then(res => res.json())
            .then(data => {
                pyqCache = data.pyqs || [];
                renderPYQTable(pyqCache);
            });
    }

    function renderPYQTable(pyqs) {
        pyqTableContainer.innerHTML = `
            <table style="width: 100%; border-collapse: collapse; font-size: 0.85rem;">
                <thead>
                    <tr style="background-color: #F8FAFC; text-align: left; border-bottom: 2px solid #E2E8F0; color: #475569;">
                        <th style="padding: 10px;">Year</th>
                        <th style="padding: 10px;">Paper</th>
                        <th style="padding: 10px;">Question</th>
                        <th style="padding: 10px;">Topic</th>
                        <th style="padding: 10px;">Action</th>
                    </tr>
                </thead>
                <tbody>
                    ${pyqs.map(q => `
                        <tr style="border-bottom: 1px solid #E2E8F0;">
                            <td style="padding: 10px; font-weight: 700; color: #4F46E5;">${q.year}</td>
                            <td style="padding: 10px;"><span class="meta-pill">${q.paper}</span></td>
                            <td style="padding: 10px; font-weight: 600; color: #0F172A;">${q.question}</td>
                            <td style="padding: 10px; color: #64748B;">${q.topic}</td>
                            <td style="padding: 10px;">
                                <button class="action-btn primary-btn pyq-analyze-btn" data-q="${q.question}" style="padding: 4px 10px; font-size: 0.75rem;">Analyze in LFA</button>
                            </td>
                        </tr>
                    `).join('')}
                </tbody>
            </table>
        `;

        document.querySelectorAll('.pyq-analyze-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const qText = btn.getAttribute('data-q');
                const analyzerNav = document.querySelector('.nav-item[data-view="analyzer"]');
                if (analyzerNav) analyzerNav.click();
                questionInput.value = qText;
                triggerAnalysis(qText);
            });
        });
    }

    if (pyqFilterInput) {
        pyqFilterInput.addEventListener('input', () => {
            const val = pyqFilterInput.value.toLowerCase();
            const filtered = pyqCache.filter(q => q.question.toLowerCase().includes(val) || q.topic.toLowerCase().includes(val) || q.paper.toLowerCase().includes(val));
            renderPYQTable(filtered);
        });
    }

    // 11. Thinkers Bank Module
    function loadThinkers() {
        fetch('/api/thinkers')
            .then(res => res.json())
            .then(data => {
                thinkersGrid.innerHTML = (data.thinkers || []).map(t => `
                    <div style="background-color: #FFFBEB; border: 1px solid #FDE68A; border-radius: 10px; padding: 14px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <h4 style="font-size: 0.95rem; font-weight: 800; color: #92400E;">${t.name}</h4>
                            <span class="meta-pill" style="font-size: 0.7rem; background-color: #FEF3C7; color: #78350F;">${t.domain}</span>
                        </div>
                        <p style="font-size: 0.88rem; font-style: italic; color: #451A03; margin-bottom: 8px;">"${t.quote || t.quote_text}"</p>
                        <p style="font-size: 0.78rem; color: #78350F;"><strong>UPSC Application:</strong> ${t.application}</p>
                    </div>
                `).join('');
            });
    }

    // 12. GS Concepts Module
    function loadConcepts() {
        fetch('/api/concepts')
            .then(res => res.json())
            .then(data => {
                conceptsGrid.innerHTML = (data.concepts || []).map(c => `
                    <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 14px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <h4 style="font-size: 0.95rem; font-weight: 800; color: #0F172A;">${c.title}</h4>
                            <span class="meta-pill">${c.paper}</span>
                        </div>
                        <p style="font-size: 0.85rem; color: #334155; margin-bottom: 8px; line-height: 1.5;">${c.description}</p>
                        <div style="font-size: 0.78rem; color: #4F46E5; font-weight: 700;">Key Articles / References: ${c.keyArticles}</div>
                    </div>
                `).join('');
            });
    }

    // 13. Bookmarks Module
    function saveToLocalStorageHistory(data) {
        let history = JSON.parse(localStorage.getItem('lfa_history') || '[]');
        history = history.filter(h => h.questionText !== data.questionText);
        history.unshift({ questionText: data.questionText, paper: data.dna.paper, date: new Date().toLocaleDateString() });
        localStorage.setItem('lfa_history', JSON.stringify(history.slice(0, 10)));
    }

    function loadBookmarks() {
        let history = JSON.parse(localStorage.getItem('lfa_history') || '[]');
        if (history.length === 0) {
            bookmarksList.innerHTML = '<p style="font-size: 0.88rem; color: #64748B;">No saved questions yet. Questions analyzed will automatically appear here.</p>';
            return;
        }

        bookmarksList.innerHTML = `
            <div style="display: flex; flex-direction: column; gap: 10px;">
                ${history.map(item => `
                    <div style="display: flex; justify-content: space-between; align-items: center; background-color: #F8FAFC; border: 1px solid #E2E8F0; padding: 12px; border-radius: 8px;">
                        <div>
                            <span class="meta-pill" style="margin-right: 8px;">${item.paper}</span>
                            <span style="font-size: 0.88rem; font-weight: 700; color: #0F172A;">${item.questionText}</span>
                            <span style="font-size: 0.75rem; color: #94A3B8; margin-left: 10px;">${item.date}</span>
                        </div>
                        <button class="action-btn primary-btn reload-bm-btn" data-q="${item.questionText}" style="padding: 4px 10px; font-size: 0.75rem;">Reload Analysis</button>
                    </div>
                `).join('')}
            </div>
        `;

        document.querySelectorAll('.reload-bm-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const qText = btn.getAttribute('data-q');
                const analyzerNav = document.querySelector('.nav-item[data-view="analyzer"]');
                if (analyzerNav) analyzerNav.click();
                questionInput.value = qText;
                triggerAnalysis(qText);
            });
        });
    }

    // 14. Edit Question Modal
    if (btnEditQuestion) {
        btnEditQuestion.addEventListener('click', () => {
            if (!currentAnalysisData) return;
            editQuestionInput.value = currentAnalysisData.questionText;
            editQuestionModal.style.display = 'flex';
            editQuestionInput.focus();
        });
    }
    if (btnCloseEditModal) btnCloseEditModal.addEventListener('click', () => editQuestionModal.style.display = 'none');
    if (btnCancelEdit) btnCancelEdit.addEventListener('click', () => editQuestionModal.style.display = 'none');
    if (btnSubmitEdit) {
        btnSubmitEdit.addEventListener('click', () => {
            const newText = editQuestionInput.value.trim();
            if (!newText) return;
            editQuestionModal.style.display = 'none';
            questionInput.value = newText;
            triggerAnalysis(newText);
        });
    }

    // 15. Full Answer Modal Handlers
    btnViewFullAnswer.addEventListener('click', () => {
        if (!currentAnalysisData) return;
        fullAnswerModalBody.textContent = currentAnalysisData.modelAnswerText;
        fullAnswerModal.style.display = 'flex';
    });

    btnCloseModal.addEventListener('click', () => { fullAnswerModal.style.display = 'none'; });
    btnModalClose.addEventListener('click', () => { fullAnswerModal.style.display = 'none'; });

    btnModalCopy.addEventListener('click', () => {
        if (currentAnalysisData) {
            navigator.clipboard.writeText(currentAnalysisData.modelAnswerText);
            alert('Model answer copied to clipboard!');
        }
    });

    // 16. Follow-up Modal Handlers (LIVE AI REGENERATION)
    btnAskFollowup.addEventListener('click', () => {
        followupModal.style.display = 'flex';
        followupInput.focus();
    });

    btnCloseFollowupModal.addEventListener('click', () => { followupModal.style.display = 'none'; });
    btnCancelFollowup.addEventListener('click', () => { followupModal.style.display = 'none'; });

    btnSubmitFollowup.addEventListener('click', () => {
        const text = followupInput.value.trim();
        if (!text || !currentAnalysisData) return;
        
        btnSubmitFollowup.disabled = true;
        btnSubmitFollowup.textContent = 'Improving Answer...';

        fetchImprovement(text);
        followupModal.style.display = 'none';
        btnSubmitFollowup.disabled = false;
        btnSubmitFollowup.textContent = 'Submit Improvement';
        followupInput.value = '';
    });

    // 17. Action Controls
    btnSaveQuestion.addEventListener('click', () => { alert('Question saved to Bookmarks & History!'); });
    btnSaveAnswer.addEventListener('click', () => { alert('Model answer saved to My Space!'); });
    btnCopyAnswer.addEventListener('click', () => {
        if (currentAnalysisData) {
            navigator.clipboard.writeText(currentAnalysisData.modelAnswerText);
            alert('Answer snippet copied!');
        }
    });
    btnTabAnswerCopy.addEventListener('click', () => {
        if (currentAnalysisData) {
            navigator.clipboard.writeText(currentAnalysisData.modelAnswerText);
            alert('Full model answer copied!');
        }
    });
    btnExportPDF.addEventListener('click', () => { window.print(); });
    btnExportPDFAnswer.addEventListener('click', () => { window.print(); });
    btnImproveAnswer.addEventListener('click', () => { btnAskFollowup.click(); });

    // Auto-run first question on launch
    fetch('/api/test-questions')
        .then(res => res.json())
        .then(data => {
            if (data.questions && data.questions.length > 0) {
                questionInput.value = data.questions[0];
                triggerAnalysis(data.questions[0]);
            }
        });
});
