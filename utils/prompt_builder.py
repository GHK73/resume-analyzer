def build_prompt(resume_text, job_desc=None):
    """
    Builds a structured prompt for resume analysis.
    Ensures consistent output format for UI parsing.
    """

    if job_desc:
        return f"""
        You are a professional resume analyzer.

        Analyze the following resume and job description carefully.

        RESUME:
        {resume_text}

        JOB DESCRIPTION:
        {job_desc}

        Provide output STRICTLY in this format:

        Summary:
        <short professional summary>

        Key Skills:
        <comma-separated skills>

        Missing Skills:
        <comma-separated missing skills based on JD>

        Match Score:
        <number>/100

        Improvement Suggestions:
        - <point 1>
        - <point 2>
        - <point 3>

        IMPORTANT:
        - Do NOT add extra explanations
        - Follow exact headings
        - Keep format clean and consistent
        """

    else:
        return f"""
        You are a professional resume analyzer.

        Analyze the following resume:

        RESUME:
        {resume_text}

        Provide output STRICTLY in this format:

        Summary:
        <short professional summary>

        Key Skills:
        <comma-separated skills>

        Improvement Suggestions:
        - <point 1>
        - <point 2>
        - <point 3>

        ATS Score:
        <number>/100

        IMPORTANT:
        - Do NOT add extra explanations
        - Follow exact headings
        - Keep format clean and consistent
        """