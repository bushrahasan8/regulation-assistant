# References

## 1. Regulation Documents

1. Republic of Türkiye. (1981). *Higher Education Law No. 2547 (Law No. 2547).* Adopted on 4 November 1981; published in the Official Gazette, No. 17506, 6 November 1981. Official source: https://www.mevzuat.gov.tr/mevzuatmetin/1.5.2547.htm

2. Council of Higher Education (YÖK). (2016). *Lisansüstü Eğitim ve Öğretim Yönetmeliği (Regulation on Postgraduate Education and Training).* Published in the Official Gazette, No. 29690, 20 April 2016. The regulation PDF used in this project is included in the original dataset.

3. Istanbul Atlas University. (2023). *İstanbul Atlas Üniversitesi Lisansüstü Eğitim-Öğretim ve Sınav Yönetmeliği (Postgraduate Education, Teaching and Examination Regulation).* Published in the Official Gazette, No. 32299, 4 September 2023. Amendments published on 13 October 2024 and 16 October 2025. Official source: https://www.atlas.edu.tr/uploads/yonergeler/Lisans%C3%BCst%C3%BC_E%C4%9Fitim-%C3%96%C4%9Fretim_ve_S%C4%B1nav_Y%C3%B6netmeli%C4%9Fi-.pdf

## 2. Software Libraries and Documentation

4. Anthropic. *Anthropic Python SDK.* Version 2.25.0. https://github.com/anthropics/anthropic-sdk-python

5. Model Context Protocol. *MCP Python SDK.* Version 2.4.1. https://py.sdk.modelcontextprotocol.io/

6. Scikit-learn. *TfidfVectorizer Documentation.* https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html

7. Scikit-learn. *Cosine Similarity Documentation.* https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html

8. NumPy. *NumPy Documentation.* Version 2.5.5. https://numpy.org/doc/

9. Saurabh Kumar. *python-dotenv.* Version 1.2.4. https://pypi.org/project/python-dotenv/

10. PyMuPDF. *PyMuPDF Documentation.* Used for PDF text extraction in Google Colab. The Colab environment reported `fitz.VersionBind` as 2.3. https://pymupdf.readthedocs.io/

## 3. AI Services

11. Anthropic. *Claude API – Claude Sonnet 5.5.* Model identifier: `claude-sonnet-5-5`. Used for question translation, answer generation, and citation verification. https://platform.claude.com/docs/

12. OpenAI. *ChatGPT – GPT-6.* Used as an AI development assistant for project planning, coding assistance, debugging, testing guidance, and documentation. https://chatgpt.com/

## 4. Development Environment

- Programming language: Python 3.15.3.
- Development environment: Visual Studio Code.
- Local environment: Python virtual environment (`.venv`).
- Data extraction environment: Google Colab.
- Operating system: macOS.

## 5. Dataset Description

The project uses three Turkish higher education regulation documents as its knowledge base. The documents were processed into individual legal articles and stored in JSON format for local retrieval.

No external benchmark dataset was used for the regulation question-answering evaluation. The evaluation questions were prepared specifically for this project.