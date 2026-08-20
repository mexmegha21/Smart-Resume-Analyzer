def generate_suggestions(
    matching_skills,
    missing_skills,
    skill_match_score,
    semantic_score
):
    suggestions = []

    # Skill match feedback
    if skill_match_score < 50:
        suggestions.append(
            "Your skill match is low. Tailor your resume more closely "
            "to the skills mentioned in the job description."
        )

    elif skill_match_score < 75:
        suggestions.append(
            "Your skill match is moderate. Highlight more relevant "
            "skills in your Skills and Projects sections."
        )

    else:
        suggestions.append(
            "Your skill match is strong. Focus on showing how you "
            "applied these skills in real projects."
        )

    # Semantic match feedback
    if semantic_score < 40:
        suggestions.append(
            "The overall resume content has limited similarity with "
            "the job description. Use more relevant role-specific "
            "keywords in your project and experience descriptions."
        )

    elif semantic_score < 70:
        suggestions.append(
            "Your resume is reasonably aligned with the job description, "
            "but some project descriptions could be tailored further."
        )

    else:
        suggestions.append(
            "Your resume content is strongly aligned with the "
            "job description."
        )

    # Matching skills
    if matching_skills:
        suggestions.append(
            "Make your matching skills easy to notice by mentioning "
            "them clearly in your Skills, Projects, and Experience sections."
        )

    # General best practice
    suggestions.append(
        "Avoid adding skills only for keyword matching. Include skills "
        "only when you can explain or demonstrate them in an interview."
    )

    return suggestions