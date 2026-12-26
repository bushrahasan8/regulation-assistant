# R8 – Observed System Failure Cases

This document records five failures observed during the development, testing, and evaluation of the Regulation Question-Answering Assistant. These cases demonstrate limitations in retrieval, response generation, response handling, and MCP communication.

## Failure Case 1: Incorrect Retrieval of Master's Admission Requirements

**Input:**
"What are the admission requirements for a master's programme?"

**Observed failure:**
The retrieval system initially failed to prioritize the relevant admission requirements article in the Istanbul Atlas University postgraduate regulation (Normal Madde 5). It returned articles that were less relevant to the question.

**Why it happened:**
TF-IDF similarity depends on vocabulary overlap. The wording of the question did not match the terminology used in the relevant legal article sufficiently well.

**Correction:**
A targeted retrieval boost was added for master's admission questions to improve the ranking of Normal Madde 5.

**Status:** Mitigated through a retrieval adjustment.

## Failure Case 2: Incomplete Answer Due to Output Truncation

**Trigger:**
A regulation question requiring a detailed explanation and multiple legal conditions.

**Observed failure:**
Claude returned an incomplete answer because the response reached the configured maximum output-token limit.

**Why it happened:**
The maximum output-token setting was insufficient for the length of the requested explanation.

**Correction:**
The output-token configuration was reviewed and increased to allow longer answers.

**Status:** Mitigated through configuration changes.

## Failure Case 3: Thinking Block Handling Error

**Trigger:**
Processing an API response containing a thinking block rather than a normal text block.

**Observed error:**
`AttributeError` occurred when the application attempted to access the `.text` attribute of a non-text response block.

**Why it happened:**
The response-processing code assumed that every content block contained text. However, Claude responses can contain different block types.

**Correction:**
A response extraction function was introduced to check the block type and extract only text blocks.

**Status:** Corrected in the current implementation.

## Failure Case 4: MCP Standard Output Interference

**Trigger:**
Running the MCP server with diagnostic output printed to the terminal's standard output stream.

**Observed failure:**
Additional debug messages interfered with MCP standard input/output communication.

**Why it happened:**
The stdio transport uses standard output for protocol messages. Ordinary print statements can corrupt this communication.

**Correction:**
Unnecessary diagnostic print statements were removed from the retrieval module.

**Status:** Corrected in the current implementation.

## Failure Case 5: Translation Failure During Evaluation (Q40)

**Input:**
The evaluation question about the selection of candidates for postgraduate education under Law No. 2547.

**Observed failure:**
The translation agent returned:

`No text response was returned.`

The resulting Turkish query was empty or unusable. Retrieval then returned irrelevant articles with zero similarity scores, and the system generated an incorrect refusal.

**Why it happened:**
The translation response did not contain a usable text block. The application did not successfully recover from this empty translation during that evaluation run.

**Correction and mitigation:**
The translation response extraction was improved, and the main application was updated to detect an empty translation and stop processing rather than continuing with an invalid search query. The Q40 evaluation result was retained as an observed failure rather than regenerated.

**Status:** The evaluation failure remains recorded; the application now has an empty-translation check.

## Summary

The five observed failures demonstrate that the system can experience retrieval errors, incomplete generation, API response-format handling problems, MCP communication interference, and translation failures.

Several issues were corrected or mitigated during development. However, the recorded Q40 failure remains part of the evaluation history and illustrates why robust error handling is important in regulation-based question-answering systems.
