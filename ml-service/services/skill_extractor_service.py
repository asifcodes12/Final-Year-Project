# This dictionary-based service extracts known skills using safe regex word boundaries.
import re
from services.interfaces import ISkillExtractor


class SkillExtractorService(ISkillExtractor):
    def __init__(self, skills_path):
        self.skills = [
            line.strip() for line in skills_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

    def extract(self, text: str) -> list[str]:
        found = []
        lower_text = (text or "").lower()
        for skill in self.skills:
            escaped = re.escape(skill.lower())
            if re.search(r"(?<![a-z0-9])" + escaped + r"(?![a-z0-9])", lower_text):
                found.append(skill)
        return sorted(set(found), key=str.lower)
