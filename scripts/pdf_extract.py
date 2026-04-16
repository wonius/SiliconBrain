"""
PDF Extraction Script using opendataloader-pdf v2.2.1
Extracts content from academic papers with full detail preservation.
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime

# Import opendataloader-pdf
from opendataloader_pdf import convert


class PaperExtractor:
    """Extract content from academic papers using opendataloader-pdf."""

    def __init__(self, output_base: str = "extracted"):
        self.output_base = Path(output_base)
        self.output_base.mkdir(parents=True, exist_ok=True)

    def extract_paper(self, pdf_path: str, paper_id: str = None) -> dict:
        """
        Extract content from a single paper.

        Args:
            pdf_path: Path to PDF file
            paper_id: Unique identifier for the paper (derived from filename if not provided)

        Returns:
            dict with extraction results
        """
        if paper_id is None:
            paper_id = Path(pdf_path).stem

        paper_dir = self.output_base / paper_id
        paper_dir.mkdir(parents=True, exist_ok=True)

        result = {
            "paper_id": paper_id,
            "pdf_path": str(pdf_path),
            "extracted_at": datetime.now().isoformat(),
            "extraction_errors": [],
            "output_files": []
        }

        try:
            # Run extraction with JSON and text output
            # JSON contains structured data (sections, metadata, etc.)
            # Text contains full text content
            convert(
                input_path=pdf_path,
                output_dir=str(paper_dir),
                format="json,text",
                quiet=True,
                keep_line_breaks=True,
                use_struct_tree=True
            )

            # List output files
            for f in paper_dir.iterdir():
                result["output_files"].append(f.name)

            # Load and parse JSON output
            json_file = paper_dir / f"{paper_id}.json"
            if json_file.exists():
                with open(json_file, "r", encoding="utf-8") as f:
                    result["json_data"] = json.load(f)
            else:
                # Try finding the json file with different naming
                json_files = list(paper_dir.glob("*.json"))
                if json_files:
                    with open(json_files[0], "r", encoding="utf-8") as f:
                        result["json_data"] = json.load(f)

            # Load text output
            text_file = paper_dir / f"{paper_id}.txt"
            if text_file.exists():
                with open(text_file, "r", encoding="utf-8") as f:
                    result["full_text"] = f.read()
            else:
                text_files = list(paper_dir.glob("*.txt"))
                if text_files:
                    with open(text_files[0], "r", encoding="utf-8") as f:
                        result["full_text"] = f.read()

            result["text_length"] = len(result.get("full_text", ""))
            result["success"] = True

        except Exception as e:
            result["extraction_errors"].append(str(e))
            result["success"] = False

        return result

    def verify_extraction(self, paper_id: str) -> bool:
        """Verify that extraction completed successfully."""
        paper_dir = self.output_base / paper_id

        # Check if directory exists and has files
        if not paper_dir.exists():
            return False

        files = list(paper_dir.iterdir())
        if len(files) < 2:  # Should have at least json and txt
            return False

        # Check text file is not empty
        txt_files = list(paper_dir.glob("*.txt"))
        if txt_files:
            if txt_files[0].stat().st_size < 100:
                return False

        return True


def extract_paper(pdf_path: str, output_base: str = "extracted") -> dict:
    """Convenience function to extract a paper from its path."""
    extractor = PaperExtractor(output_base)
    paper_id = Path(pdf_path).stem
    return extractor.extract_paper(pdf_path, paper_id)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_extract.py <pdf_path> [output_dir]")
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "extracted"

    print(f"Extracting: {pdf_path}")
    print(f"Output dir: {output_dir}")

    result = extract_paper(pdf_path, output_dir)

    print(f"\nPaper ID: {result['paper_id']}")
    print(f"Success: {result['success']}")
    print(f"Text length: {result.get('text_length', 0)} characters")
    print(f"Output files: {result.get('output_files', [])}")

    if result.get("extraction_errors"):
        print(f"\nErrors:")
        for err in result["extraction_errors"]:
            print(f"  - {err}")
