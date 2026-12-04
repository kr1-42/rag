"""Command-line interface for the RAG system (exposed through Python Fire)."""


class CLI:
    """Entry point for every command: `uv run python -m src <command>`.

    Fire maps each public method to a sub-command and each parameter
    to a `--flag`. Keep this class thin: validate inputs, call the
    service classes (Indexer, Retriever, Generator, Evaluator), write
    the output. Methods starting with `_` are hidden from Fire.
    """

    def __init__(self) -> None:
        """Set up shared state (lazily-loaded index / model)."""
        # TODO: self._retriever = None  -> load index only when needed
        # TODO: self._generator = None  -> load Qwen only when needed
        ...

    # ------------------------------------------------------------------
    # Commands required by the subject (VI.6)
    # ------------------------------------------------------------------

    def index(
        self,
        max_chunk_size: int = 2000,
        raw_dir: str = "data/raw",
        processed_dir: str = "data/processed",
    ) -> None:
        """Ingest raw_dir, chunk every file and persist the index.

        Args:
            max_chunk_size: Max characters per chunk (must be 1..2000).
            raw_dir: Corpus to index.
            processed_dir: Where the index is saved.
        """
        # 1. validate max_chunk_size (int, > 0, <= 2000) and raw_dir exists
        # 2. walk raw_dir, pick useful files (.py, .md, .rst, .txt ...)
        # 3. chunk with tqdm: Python strategy vs Markdown/text strategy
        #    -> keep file_path exactly as "data/raw/..." + char spans
        # 4. build BM25 or TF-IDF over the chunks
        # 5. save chunks + index to processed_dir
        # 6. print "Ingestion complete! Indices saved under ..."
        ...

    def search(
        self,
        query: str,
        k: int = 10,
        processed_dir: str = "data/processed",
    ) -> None:
        """Print the top-k sources for a single query.

        Args:
            query: The question.
            k: Number of sources to return.
            processed_dir: Where the index was saved.
        """
        # 1. validate query (non-empty str) and k (int > 0)
        # 2. load index (error message if missing -> "run index first")
        # 3. retrieve -> List[MinimalSource]
        # 4. print as MinimalSearchResults JSON
        ...

    def search_dataset(
        self,
        dataset_path: str,
        k: int = 10,
        save_directory: str = "data/output/search_results",
        processed_dir: str = "data/processed",
    ) -> None:
        """Search every question of a dataset and save the results.

        Args:
            dataset_path: JSON file parsed as RagDataset.
            k: Number of sources per question.
            save_directory: Output folder (scope it by dataset!).
            processed_dir: Where the index was saved.
        """
        # 1. validate k, load + validate dataset JSON (RagDataset)
        # 2. load index once
        # 3. for each question (tqdm): retrieve -> MinimalSearchResults
        # 4. wrap in StudentSearchResults(search_results=..., k=k)
        # 5. write to save_directory/<dataset file name>, mkdir if needed
        # 6. print "Saved student_search_results to ..."
        # perf: 200 questions in < 90 s
        ...

    def answer(
        self,
        query: str,
        k: int = 10,
        processed_dir: str = "data/processed",
        model_name: str = "Qwen/Qwen3-0.6B",
    ) -> None:
        """Retrieve context for a single query and generate an answer.

        Args:
            query: The question.
            k: Number of sources used as context.
            processed_dir: Where the index was saved.
            model_name: LLM used for generation.
        """
        # 1. validate query and k
        # 2. retrieve top-k sources (reuse the search logic)
        # 3. read chunk text, build prompt within the token budget
        # 4. generate with the model
        # 5. print as MinimalAnswer JSON
        ...

    def answer_dataset(
        self,
        student_search_results_path: str,
        save_directory: str = "data/output/search_results_and_answer",
        model_name: str = "Qwen/Qwen3-0.6B",
    ) -> None:
        """Generate answers for every entry of a search results file.

        Args:
            student_search_results_path: JSON parsed as
                StudentSearchResults (output of search_dataset).
            save_directory: Output folder (scope it by dataset!).
            model_name: LLM used for generation.
        """
        # 1. load + validate StudentSearchResults JSON
        # 2. load model once
        # 3. for each result (tqdm): read source text from the spans,
        #    build prompt, generate -> MinimalAnswer
        # 4. wrap in StudentSearchResultsAndAnswer(search_results=..., k=...)
        # 5. write to save_directory/<same file name>
        # 6. print "Saved student_search_results_and_answer to ..."
        ...

    def evaluate(
        self,
        student_search_results_path: str,
        dataset_path: str,
        k: int = 10,
    ) -> None:
        """Print recall@1/3/5/k against a ground-truth dataset.

        Args:
            student_search_results_path: Your StudentSearchResults JSON.
            dataset_path: AnsweredQuestions dataset (ground truth).
            k: Largest k to report.
        """
        # 1. load both files, match questions by question_id
        # 2. per question: share of correct sources found in top-n
        #    found = same file_path AND IoU of char ranges >= 0.05
        # 3. average over questions, print Recall@1, @3, @5, @k
        # never import or call the moulinette
        ...

    # ------------------------------------------------------------------
    # Private helpers (not exposed by Fire)
    # ------------------------------------------------------------------

    def _check_k(self, k: int) -> None:
        """Raise a clear error if k is not a positive int."""
        # careful: Fire may give you a str/float/bool -> check the type
        ...

    def _check_query(self, query: str) -> None:
        """Raise a clear error if query is empty or not a string."""
        ...

    def _load_json(self, path: str) -> object:
        """Read a JSON file, turning missing/malformed files into errors."""
        # FileNotFoundError, json.JSONDecodeError, pydantic.ValidationError
        ...

    def _save_json(self, data: object, save_directory: str,
                   file_name: str) -> str:
        """Write a pydantic model to save_directory/file_name.

        Returns:
            The path written.
        """
        ...
