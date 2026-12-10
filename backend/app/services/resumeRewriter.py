import re
from typing import Iterable, List, Tuple

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BULLET_PATTERN = re.compile(
    r"^\s*(?:\(cid:\s*127\)|[•●▪◦‣⁃])\s*"
)

DATE_PATTERN = re.compile(
    r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\b.*\b20\d{2}\b|\b20\d{2}\b",
    re.IGNORECASE,
)

SKILL_CATEGORIES = {
    "Languages": {
        "python", "java", "javascript", "typescript",
        "c", "c++", "c#", "go", "kotlin", "swift"
    },
    "Frameworks": {
        "react", "fastapi", "spring boot", "django",
        "flask", "angular", "vue", "three.js", "node.js"
    },
    "Databases": {
        "sql", "mysql", "postgresql", "mongodb",
        "sqlite", "oracle"
    },
    "Tools": {
        "git", "github", "docker", "kubernetes",
        "aws", "azure", "vite", "postman"
    },
}


def _as_lines(value) -> List[str]:
    """
    Convert extracted resume information into clean lines.

    Handles strings, lists and empty values.
    """

    if value is None:
        return []

    if isinstance(value, str):
        values = value.splitlines()

    elif isinstance(value, Iterable):
        values = []

        for item in value:
            if item is not None:
                values.extend(str(item).splitlines())

    else:
        values = [str(value)]

    cleaned = []

    for value in values:
        line = str(value).replace("\x0c", " ").strip()
        line = line.replace("\u00a0", " ")

        # Remove unnecessary whitespace.
        line = re.sub(r"\s+", " ", line)

        if line:
            cleaned.append(line)

    return cleaned


def _remove_bullet(line: str) -> Tuple[str, bool]:
    """
    Remove existing bullet symbols.

    This prevents duplicate bullets when Word adds its own
    bullet formatting.
    """

    match = BULLET_PATTERN.match(line)

    if match:
        return line[match.end():].strip(), True

    return line.strip(), False


def _looks_like_entry_heading(line: str, section: str) -> bool:
    """
    Decide whether a line represents a new project or job title.
    """

    if DATE_PATTERN.search(line):
        return True

    if section == "projects":
        if "|" in line:
            return True

        if "(" in line and ")" in line:
            return True

    return False


def _group_entries(value, section: str):
    """
    Organise extracted content into headings and bullet points.

    Wrapped PDF lines are joined together instead of being
    incorrectly treated as separate bullet points.
    """

    lines = _as_lines(value)

    entries = []
    current = None

    def save_current():
        nonlocal current

        if current and (current["title"] or current["bullets"]):

            current["bullets"] = [
                bullet
                for bullet in current["bullets"]
                if bullet.strip()
            ]

            entries.append(current)

        current = None

    for raw_line in lines:

        line, is_bullet = _remove_bullet(raw_line)

        if not line:
            continue

        # An explicitly marked bullet starts a description.
        if is_bullet:

            if current is None:
                current = {
                    "title": "",
                    "bullets": []
                }

            current["bullets"].append(line)

            continue

        # First line becomes the entry heading.
        if current is None:

            current = {
                "title": line,
                "bullets": []
            }

            continue

        # A new heading starts a new entry.
        if current["bullets"] and _looks_like_entry_heading(
            line, section
        ):

            save_current()

            current = {
                "title": line,
                "bullets": []
            }

        elif current["bullets"]:

            # Join wrapped text to the previous bullet.
            current["bullets"][-1] = (
                current["bullets"][-1] + " " + line
            ).strip()

        elif current["title"] and _looks_like_entry_heading(
            line, section
        ):

            save_current()

            current = {
                "title": line,
                "bullets": []
            }

        else:

            # Join wrapped heading text.
            current["title"] = (
                current["title"] + " " + line
            ).strip()

    save_current()

    # If no bullet markers were found, retain the original lines
    # rather than inventing a heading/bullet structure.
    if entries and all(not entry["bullets"] for entry in entries):

        return [
            {
                "title": line,
                "bullets": []
            }
            for line in lines
        ]

    return entries


def _prioritise_skills(skills, job):
    """
    Put required and preferred job skills before other skills.
    """

    skills = list(
        dict.fromkeys(
            str(skill).strip()
            for skill in (skills or [])
            if str(skill).strip()
        )
    )

    required = {
        str(skill).strip().lower()
        for skill in getattr(job, "requiredSkills", []) or []
    }

    preferred = {
        str(skill).strip().lower()
        for skill in getattr(job, "preferredSkills", []) or []
    }

    def priority(skill):

        lowered = skill.lower()

        if lowered in required:
            return 0

        if lowered in preferred:
            return 1

        return 2

    return sorted(
        skills,
        key=lambda skill: (priority(skill), skill.lower())
    )


def _add_bottom_border(paragraph):
    """
    Add a subtle line underneath section headings.
    """

    p = paragraph._p
    p_pr = p.get_or_add_pPr()

    p_bdr = OxmlElement("w:pBdr")

    bottom = OxmlElement("w:bottom")

    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "3")
    bottom.set(qn("w:color"), "A5A58D")

    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def _add_section_heading(document, text):
    """
    Create a consistent section heading.
    """

    paragraph = document.add_paragraph()

    paragraph.paragraph_format.space_before = Pt(9)
    paragraph.paragraph_format.space_after = Pt(4)
    paragraph.paragraph_format.keep_with_next = True

    run = paragraph.add_run(text.upper())

    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(83, 91, 70)

    _add_bottom_border(paragraph)

    return paragraph


def _add_bullet(document, text):
    """
    Add one properly formatted Word bullet.
    """

    paragraph = document.add_paragraph(style="List Bullet")

    paragraph.paragraph_format.left_indent = Inches(0.22)
    paragraph.paragraph_format.first_line_indent = Inches(-0.14)
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.paragraph_format.line_spacing = 1.0
    paragraph.paragraph_format.keep_together = True

    run = paragraph.add_run(text)

    run.font.name = "Arial"
    run.font.size = Pt(9)

    return paragraph


def _add_entry(document, entry):
    """
    Add a project or experience entry.

    The title is bold.
    Its descriptions appear underneath as bullet points.
    """

    title = entry.get("title", "").strip()
    bullets = entry.get("bullets", [])

    if title:

        paragraph = document.add_paragraph()

        paragraph.paragraph_format.space_before = Pt(4)
        paragraph.paragraph_format.space_after = Pt(1)
        paragraph.paragraph_format.keep_with_next = bool(bullets)

        run = paragraph.add_run(title)

        run.bold = True
        run.font.name = "Arial"
        run.font.size = Pt(9.5)

    for bullet in bullets:

        if bullet.strip():
            _add_bullet(document, bullet.strip())


def _add_education(document, education):
    """
    Format education entries without unnecessary bullets.
    """

    lines = _as_lines(education)

    if not lines:
        return

    merged_lines = []

    for line in lines:

        # Join dates that were split across PDF lines.
        if (
            merged_lines
            and re.match(r"^20\d{2}\b", line)
            and re.search(
                r"(?:20\d{2}\s*[-–]\s*[A-Za-z]+|[-–])$",
                merged_lines[-1]
            )
        ):

            merged_lines[-1] += " " + line

        else:
            merged_lines.append(line)

    qualification_words = (
        "bachelor",
        "diploma",
        "master",
        "certificate",
        "associate",
        "doctor"
    )

    for line in merged_lines:

        paragraph = document.add_paragraph()

        paragraph.paragraph_format.space_after = Pt(2)
        paragraph.paragraph_format.keep_together = True

        run = paragraph.add_run(line)

        run.font.name = "Arial"
        run.font.size = Pt(9)

        if line.lower().startswith(qualification_words):
            run.bold = True


def _add_skills(document, skills, job):
    """
    Organise skills into categories.

    Skills relevant to the job are prioritised.
    """

    ordered = _prioritise_skills(skills, job)

    if not ordered:
        return

    grouped = {
        category: []
        for category in SKILL_CATEGORIES
    }

    grouped["Other"] = []

    for skill in ordered:

        lowered = skill.lower()
        placed = False

        for category, known_skills in SKILL_CATEGORIES.items():

            if lowered in known_skills:

                grouped[category].append(skill)
                placed = True

                break

        if not placed:
            grouped["Other"].append(skill)

    for category, values in grouped.items():

        if values:

            paragraph = document.add_paragraph()

            paragraph.paragraph_format.space_after = Pt(2)

            label = paragraph.add_run(category + ": ")

            label.bold = True
            label.font.name = "Arial"
            label.font.size = Pt(9)

            value_run = paragraph.add_run(", ".join(values))

            value_run.font.name = "Arial"
            value_run.font.size = Pt(9)


def create_tailored_resume(resume, job, output_path):
    """
    Generate a clean, ATS-friendly Word resume.

    Uses information already extracted from the uploaded resume.
    Does not invent qualifications or experience.
    """

    document = Document()

    section = document.sections[0]

    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.7)
    section.right_margin = Inches(0.7)

    # Default document font and spacing.
    normal = document.styles["Normal"]

    normal.font.name = "Arial"
    normal.font.size = Pt(9)

    normal.paragraph_format.space_after = Pt(2)
    normal.paragraph_format.line_spacing = 1.0

    name = str(
        getattr(resume, "name", "") or "Unknown"
    ).strip()

    name_paragraph = document.add_paragraph()

    name_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name_paragraph.paragraph_format.space_after = Pt(2)

    name_run = name_paragraph.add_run(name.upper())

    name_run.bold = True
    name_run.font.name = "Arial"
    name_run.font.size = Pt(17)
    name_run.font.color.rgb = RGBColor(48, 52, 43)

    contact_items = []

    email = str(
        getattr(resume, "email", "") or ""
    ).strip()

    if email and email.lower() != "unknown":
        contact_items.append(email)

    contact = document.add_paragraph()

    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.paragraph_format.space_after = Pt(5)

    if contact_items:

        contact_run = contact.add_run(
            " | ".join(contact_items)
        )

        contact_run.font.name = "Arial"
        contact_run.font.size = Pt(8.5)
        contact_run.font.color.rgb = RGBColor(90, 90, 90)

    # --------------------------------------------------
    # EDUCATION
    # --------------------------------------------------

    education = getattr(resume, "education", [])

    if _as_lines(education):

        _add_section_heading(document, "Education")

        _add_education(document, education)

    skills = getattr(resume, "skills", [])

    if skills:

        _add_section_heading(document, "Technical Skills")

        _add_skills(document, skills, job)

    

    projects = _group_entries(
        getattr(resume, "projects", []),
        "projects"
    )

    if projects:

        _add_section_heading(document, "Projects")

        for entry in projects:
            _add_entry(document, entry)



    experience = _group_entries(
        getattr(resume, "experience", []),
        "experience"
    )

    if experience:

        _add_section_heading(document, "Experience")

        for entry in experience:
            _add_entry(document, entry)

   

    certifications = _as_lines(
        getattr(resume, "certifications", [])
    )

    if certifications:

        _add_section_heading(document, "Certifications")

        for item in certifications:
            _add_bullet(document, item)



    document.save(output_path)

    return output_path