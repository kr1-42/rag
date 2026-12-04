"""Command-line interface (Python Fire) for the RAG system."""
from pathlib import Path
from typing import List

import fire  # type: ignore[import-untyped]
from pydantic import ValidationError
from tqdm import tqdm  # type: ignore[import-untyped]

from src.models import (
    MinimalSearchResults,
    MinimalSource,
    RagDataset,
    StudentSearchResults,
)


def search_query(query: str, k: int) -> List[MinimalSource]:
    """Return the top-k sources for one query (TODO: real retrieval)."""
    return []


class Cli:
    """Commands: index, search, search_dataset, answer, answer_dataset,
    evaluate."""

    def index(self, max_chunk_size: int = 2000) -> None:
        """Ingest data/raw/ and build the index under data/processed/."""
        print("TODO: index")

    def search(self, query: str, k: int = 10) -> None:
        """Print the top-k sources for a single query."""
        if not query.strip() or k <= 0:
            print("Error: query must be non-empty and k > 0")
            return
        for source in search_query(query, k):
            print(source.model_dump_json())

    def search_dataset(self, dataset_path: str, k: int = 10,
                       save_directory: str = "data/output/search_results"
                       ) -> None:
        """Search a whole dataset and write a StudentSearchResults JSON."""
        try:
            raw = Path(dataset_path).read_text()
            dataset = RagDataset.model_validate_json(raw)
        except (OSError, ValidationError) as err:
            print(f"Error: cannot load dataset: {err}")
            return
        results = [
            MinimalSearchResults(
                question_id=q.question_id,
                question=q.question,
                retrieved_sources=search_query(q.question, k),
            )
            for q in tqdm(dataset.rag_questions, desc="Searching")
        ]
        out = StudentSearchResults(search_results=results, k=k)
        out_dir = Path(save_directory)
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / Path(dataset_path).name
        out_file.write_text(out.model_dump_json(indent=2))
        print(f"Saved student_search_results to {out_file}")

    def answer(self, query: str, k: int = 10) -> None:
        """Answer a single query using the retrieved context."""
        print("TODO: answer")

    def answer_dataset(self, student_search_results_path: str,
                       save_directory: str) -> None:
        """Generate answers for a search-results file."""
        print("TODO: answer_dataset")

    def evaluate(self, student_search_results_path: str,
                 dataset_path: str) -> None:
        """Report recall@k against a ground-truth dataset."""
        print("TODO: evaluate")


def main() -> None:
    """Entry point."""
    fire.Fire(Cli)


if __name__ == "__main__":
    main()
