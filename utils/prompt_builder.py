from traceback import StackSummary


def build_prompt(resume_text, job_desc = None):
    if job_desc:
        return f"""
        Analyze the resume:
        {resume_text}

        Job Description:
        {job_desc}

        Provide:
        1. Summary 
        2. Key Skills
        3. Missing Skills
        4. Match Score(0-100)
        5. Improvement Suggestions
        """
    
    else:
        return f"""
        Analyze the resume:
        {resume_text}

        Provide:
        1. Summary 
        2. Key Skills
        3. Improvement Suggestions
        4. ATS Score(0-100)
        """