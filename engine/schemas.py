from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class QuestionDNA(BaseModel):
    examination: str = "UPSC CSE Mains"
    paper: str  # Essay, GS-I, GS-II, GS-III, GS-IV
    section: str = "Section A"
    questionType: str  # Philosophical, Empirical, Analytical, Case Study, Policy Evaluation
    subject: str
    topic: str
    subtopic: str
    directive: str  # Examine, Discuss, Critically Analyze, Elucidate, Comment, Evaluate
    marks: int = 250
    wordLimit: int = 1000
    difficulty: str = "High"  # Low, Medium, High (AI Estimate)
    nature: str = "Contemporary / Abstract"  # Static, Current, Hybrid, Contemporary / Abstract
    coreTheme: str
    keywords: List[str] = []
    explicitDemands: List[str] = []
    implicitDemands: List[str] = []
    centralTension: str
    expectedDepth: str = "Comprehensive analytical depth with multi-dimensional evidence and synthesis."

class QuestionInterpretation(BaseModel):
    realMeaning: str
    examinerIntent: str
    whatToAddress: List[str]
    whatToEmphasize: List[str]
    whatToAvoid: List[str]
    hiddenDimensions: List[str]

class WeightageAllocation(BaseModel):
    section: str
    percentage: int
    rationale: str

class VisualBranch(BaseModel):
    title: str
    nodes: List[str]

class VisualSpec(BaseModel):
    diagramType: str  # mindmap, flowchart, cause_effect, stakeholder_map, timeline, comparison
    centralNode: str
    subtitle: Optional[str] = ""
    branches: List[VisualBranch]

class RoadmapStep(BaseModel):
    stepNumber: int
    title: str
    subtitle: str
    keyPointers: List[str] = []

class KeyThinker(BaseModel):
    name: str
    quoteOrConcept: str

class ValueAddition(BaseModel):
    writingTips: List[str]
    thinkersAndConcepts: List[KeyThinker]
    usefulExamples: List[str]
    sources: List[str] = []

class QualityCheck(BaseModel):
    overallScore: int  # 0 to 100
    questionRelevance: int  # 0 to 10
    demandCoverage: int  # 0 to 10
    directiveCompliance: int  # 0 to 10
    analysisDepth: int  # 0 to 10
    structureFlow: int  # 0 to 10
    examplesQuality: int  # 0 to 10
    factualReliability: int  # 0 to 10
    wordLimitCompliance: int  # 0 to 10
    conclusionImpact: int  # 0 to 10
    upscSuitability: int  # 0 to 10
    strongestFeature: str
    mostImportantImprovement: str

class AnalysisResult(BaseModel):
    questionId: str
    questionText: str
    mode: str  # ESSAY or GS_MAINS
    dna: QuestionDNA
    interpretation: QuestionInterpretation
    explicitDemands: List[str]
    implicitDemands: List[str]
    weightage: List[WeightageAllocation]
    painPoints: List[str]
    dimensions: List[str]
    thinkingFramework: str
    roadmap: List[RoadmapStep]
    visualization: VisualSpec
    thesisStatement: Optional[str] = None
    modelAnswerText: str
    modelAnswerWordCount: int
    readTimeMinutes: int
    valueAddition: ValueAddition
    qualityCheck: QualityCheck
