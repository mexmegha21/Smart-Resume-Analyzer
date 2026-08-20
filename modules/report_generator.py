def generate_text_report(
    resume_name,
    overall_score,
    skill_match_score,
    semantic_score,
    matching_skills,
    missing_skills,
    suggestions
):
    report = []

    report.append("SMART RESUME ANALYZER REPORT")
    report.append("=" * 35)
    report.append("")

    report.append(f"Resume: {resume_name}")
    report.append("")

    report.append("MATCH SCORES")
    report.append("-" * 20)
    report.append(f"Overall Match: {overall_score:.1f}%")
    report.append(f"Skill Match: {skill_match_score:.1f}%")
    report.append(f"Semantic Match: {semantic_score:.1f}%")
    report.append("")

    report.append("MATCHING SKILLS")
    report.append("-" * 20)

    if matching_skills:
        for skill in matching_skills:
            report.append(f"- {skill}")
    else:
        report.append("No matching skills found.")

    report.append("")

    report.append("MISSING SKILLS")
    report.append("-" * 20)

    if missing_skills:
        for skill in missing_skills:
            report.append(f"- {skill}")
    else:
        report.append("No missing skills detected.")

    report.append("")

    report.append("RECOMMENDATIONS")
    report.append("-" * 20)

    for suggestion in suggestions:
        report.append(f"- {suggestion}")

    report.append("")
    report.append(
        "Generated using Smart Resume Analyzer"
    )

    return "\n".join(report)