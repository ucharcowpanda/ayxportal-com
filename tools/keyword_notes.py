from dataclasses import dataclass, field
from typing import List, Optional, Dict
from datetime import datetime

@dataclass
class KeywordNote:
    """Represents a single keyword note with metadata."""
    keyword: str
    context: str
    source_url: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"))
    importance: int = 1  # 1 (low) to 5 (high)

    def to_simple_dict(self) -> Dict:
        return {
            "keyword": self.keyword,
            "context": self.context[:60],
            "source": self.source_url,
            "tags": self.tags,
            "created": self.created_at,
            "priority": self.importance
        }

@dataclass
class KeywordNoteCollection:
    """Manages a collection of KeywordNote instances."""
    notes: List[KeywordNote] = field(default_factory=list)
    category: str = "general"

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def filter_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if keyword.lower() in n.keyword.lower()]

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def get_high_priority(self, min_importance: int = 4) -> List[KeywordNote]:
        return [n for n in self.notes if n.importance >= min_importance]

    def sort_by_date(self, reverse: bool = True) -> None:
        self.notes.sort(key=lambda n: n.created_at, reverse=reverse)

    def format_summary(self) -> str:
        if not self.notes:
            return f"[{self.category}] No notes."
        lines = [f"=== {self.category.upper()} Keyword Notes ({len(self.notes)} total) ==="]
        for idx, note in enumerate(self.notes, 1):
            lines.append(f"  {idx}. [{note.keyword}] (importance {note.importance})")
            lines.append(f"       Context: {note.context[:80]}...")
            if note.source_url:
                lines.append(f"       URL: {note.source_url}")
            if note.tags:
                lines.append(f"       Tags: {', '.join(note.tags[:3])}")
        return "\n".join(lines)

def format_notes_as_table(notes: List[KeywordNote]) -> str:
    """Return a simple text table of notes."""
    if not notes:
        return "No notes to display."
    header = f"{'Keyword':<20} {'Importance':<10} {'Tags':<25} {'Created':<20}"
    sep = "-" * len(header)
    rows = [header, sep]
    for n in notes:
        tags_joined = ", ".join(n.tags[:3]) if n.tags else "-"
        rows.append(f"{n.keyword:<20} {n.importance:<10} {tags_joined:<25} {n.created_at:<20}")
    return "\n".join(rows)

def build_sample_collection() -> KeywordNoteCollection:
    """Create a sample collection with demo data."""
    collection = KeywordNoteCollection(category="sample")
    sample_data = [
        ("爱游戏", "核心关键词，用于游戏平台关联分析", None, ["游戏", "平台"], 4),
        ("游戏社区", "用户互动与内容分享场景", "https://ayxportal.com", ["社区", "社交"], 3),
        ("数据分析", "关键词热度与用户行为分析", "https://ayxportal.com/analytics", ["分析", "数据"], 5),
        ("用户体验", "提升用户留存的关键指标", None, ["UX", "留存"], 2),
    ]
    for kw, ctx, src, tags, imp in sample_data:
        note = KeywordNote(
            keyword=kw,
            context=ctx,
            source_url=src,
            tags=tags,
            importance=imp
        )
        collection.add_note(note)
    return collection

def main():
    # Create sample collection and demonstrate functionality
    sample = build_sample_collection()
    print(sample.format_summary())
    print()
    print("=== High priority notes ===")
    high = sample.get_high_priority(min_importance=3)
    print(format_notes_as_table(high))
    print()
    print("=== Filter by '爱游戏' ===")
    filtered = sample.filter_by_keyword("爱游戏")
    for note in filtered:
        print(f"  Found: {note.keyword} | {note.context[:60]}")

if __name__ == "__main__":
    main()