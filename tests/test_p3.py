
import unittest

from document_reader import filter_documents

from text_processor import (
    advanced_normalize,
    tokenize,
    stem_word,
    process_advanced_text
)

from search_engine import (
    search_advanced,
    generate_advanced_preview,
    search_documents
)


class TestP3Features(unittest.TestCase):

    def setUp(self):

        self.documents = [
            {
                "filename": "sample1.txt",
                "content": "Python programming"
            },
            {
                "filename": "sample2.txt",
                "content": "Software development"
            },
            {
                "filename": "sample3.docx",
                "content": "Python programs"
            }
        ]

    def test_filter_all(self):

        self.assertEqual(
            len(filter_documents(self.documents, "all")),
            3
        )

    def test_filter_txt(self):

        self.assertEqual(
            len(filter_documents(self.documents, "txt")),
            2
        )

    def test_filter_docx(self):

        self.assertEqual(
            len(filter_documents(self.documents, "docx")),
            1
        )

    def test_filter_invalid_type(self):

        with self.assertRaises(ValueError):

            filter_documents(self.documents, "pdf")

    def test_filter_case_insensitive(self):

        self.assertEqual(
            len(filter_documents(self.documents, "TXT")),
            2
        )

    def test_filter_immutability(self):

        filter_documents(self.documents, "txt")

        self.assertEqual(len(self.documents), 3)

    def test_advanced_normalization(self):

        self.assertEqual(
            advanced_normalize("CAFÉ"),
            "cafe"
        )

    def test_tokenization(self):

        self.assertEqual(
            tokenize("Python, Software!"),
            ["python", "software"]
        )

    def test_stemming(self):

        self.assertEqual(
            stem_word("programming"),
            "program"
        )

    def test_plural_stemming(self):

        self.assertEqual(
            stem_word("programs"),
            "program"
        )

    def test_advanced_processing(self):

        self.assertEqual(
            process_advanced_text(
                "Programs Programming"
            ),
            ["program", "program"]
        )

    def test_advanced_search(self):

        self.assertEqual(
            search_advanced(
                "Programs Programming Programmed",
                "program"
            ),
            3
        )

    def test_advanced_no_match(self):

        self.assertEqual(
            search_advanced(
                "Software development",
                "Python"
            ),
            0
        )

    def test_invalid_advanced_query(self):

        with self.assertRaises(ValueError):

            search_advanced(
                "Python Software",
                "Python Software"
            )

    def test_advanced_preview(self):

        preview = generate_advanced_preview(
            "Students are programming.",
            "program"
        )

        self.assertIn("programming", preview)

    def test_advanced_document_search(self):

        results = search_documents(
            self.documents,
            "program",
            "advanced"
        )

        self.assertEqual(len(results), 2)


if __name__ == "__main__":

    unittest.main()
