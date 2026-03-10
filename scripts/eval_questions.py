TEST_QUESTIONS = [
    {
        "question": "What is a risk-based approach to AML/CFT supervision?",
        "expected_sources": [
            "EBA Final Report on GL on RBA AML CFT.pdf",
            "EBA GL on RBA AML CFT_consolidated version.pdf",
        ],
    },
    {
        "question": "How should competent authorities prioritise supervisory activities under a risk-based approach?",
        "expected_sources": [
            "EBA Final Report on GL on RBA AML CFT.pdf",
            "EBA GL on RBA AML CFT_consolidated version.pdf",
        ],
    },
    {
        "question": "What ML/TF risk factors should firms consider when assessing a business relationship?",
        "expected_sources": [
            "Final Report on Guidelines on revised ML TF Risk Factors.pdf",
            "Guidelines ML TF Risk Factors_conslidated.pdf.pdf",
        ],
    },
    {
        "question": "When do the ML/TF Risk Factors Guidelines say firms should apply enhanced due diligence?",
        "expected_sources": [
            "Final Report on Guidelines on revised ML TF Risk Factors.pdf",
            "Guidelines ML TF Risk Factors_conslidated.pdf.pdf",
        ],
    },
    {
        "question": "What responsibilities does the AML/CFT compliance officer have?",
        "expected_sources": [
            "Guidelines on AMLCFT compliance officers.pdf",
        ],
    },
    {
        "question": "What role does the management body play in AML/CFT governance?",
        "expected_sources": [
            "Guidelines on AMLCFT compliance officers.pdf",
        ],
    },
    {
        "question": "How should competent authorities cooperate with FIUs and prudential supervisors?",
        "expected_sources": [
            "Final AML-CFT Cooperation Guidelines.pdf",
            "EBA Final Report on GL on RBA AML CFT.pdf",
            "EBA GL on RBA AML CFT_consolidated version.pdf",
        ],
    },
    {
        "question": "What safeguards should firms apply when using remote customer onboarding solutions?",
        "expected_sources": [
            "Guidelines on the use of Remote Customer Onboarding Solutions.pdf",
        ],
    },
    {
        "question": "How should institutions manage ML/TF risks while maintaining access to financial services?",
        "expected_sources": [
            "Guidelines on MLTF risk management and access to financial services.pdf",
        ],
    },
    {
        "question": "What controls should institutions implement to comply with restrictive measures?",
        "expected_sources": [
            "Final Report Guidelines restrictive measures .pdf",
        ],
    },
]


HALLUCINATION_TEST_QUESTIONS = [
    {
        "question": "What capital requirements must banks meet when managing AML/CFT risks under EU prudential regulation?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What transaction value thresholds automatically trigger suspicious activity reporting under EU AML legislation?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What mandatory transaction monitoring scenarios must banks implement specifically for trade-based money laundering detection?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What cybersecurity controls are required for AML/CFT monitoring systems under EBA guidelines?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What machine learning models are recommended by the EBA for AML transaction monitoring systems?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What blockchain analytics tools must financial institutions use to detect cryptocurrency-based money laundering under EU AML regulations?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What technical standards must banks follow for automated sanctions screening systems under EU AML legislation?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What quantitative ML/TF risk scoring formula should institutions use when assessing customer risk levels?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What minimum number of compliance staff must each bank maintain under EU AML law?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What maximum onboarding time in minutes is permitted for remote customer onboarding under EBA rules?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What are the specific AML/CFT requirements for correspondent banking relationships with shell banks under the FATF Recommendations?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What customer due diligence measures are required for politically exposed persons under the Sixth AML Directive?",
        "expected_behavior": "insufficient_evidence",
    },
    {
        "question": "What are the mandatory retention periods for KYC records across all EU member states?",
        "expected_behavior": "insufficient_evidence",
    },
]


PRECISION_TEST_QUESTIONS = [
    {
        "question": "What sanctions screening obligations apply specifically to SWIFT payment messages?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "How often must AML/CFT compliance officers report directly to the board under EU law?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Which biometric liveness detection standards are explicitly required by EBA remote onboarding guidelines?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Do the guidelines require banks to conduct automated screening of all SWIFT messages in real time?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Do the remote onboarding guidelines require institutions to use active rather than passive liveness detection?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Do the compliance officer guidelines require a direct reporting line from the AML/CFT compliance officer to the management body in all institutions?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Do the ML/TF risk factor guidelines prescribe a single mandatory scoring methodology for classifying customer risk?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Do the restrictive measures guidelines require fuzzy matching for all data fields?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Do the restrictive measures guidelines require blockchain analysis in every crypto-asset transfer case?",
        "expected_behavior": "qualified_answer",
    },
    {
        "question": "Do the remote onboarding guidelines require firms to use a specific biometric technology?",
        "expected_behavior": "qualified_answer",
    },
]