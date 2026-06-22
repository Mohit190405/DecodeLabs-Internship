Create a Python repository named **DecodeLabs-Internship** that contains **4 separate Generative AI mini-projects** with clean folder structure, README files, requirements files, and starter code for each project.

## Repository Goal

This repository is an internship project portfolio containing 4 AI-based Python applications using the **OpenAI Python SDK** and `.env` based API key configuration.

## Tech Stack

* Python 3
* OpenAI Python SDK
* python-dotenv
* requests
* Pillow
* markdown (where needed)

## Required Repository Structure

Create the repository with this structure:

DecodeLabs-Internship/
│── README.md
│
├── Project_1_Chatbot_With_Memory/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── Project_2_Copywriting_Tone_Transformer/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── Project_3_Image_Generation_Studio/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── generated_images/
│   └── README.md
│
└── Project_4_Code_Reviewer_Explainer/
├── main.py
├── requirements.txt
├── .env.example
├── outputs/
├── sample_buggy_code.py
└── README.md

---

# Project 1: Custom AI Chatbot with Memory

## Goal

Build a terminal chatbot that remembers previous messages during the live session.

## Requirements

* Use the official OpenAI Python SDK
* Load API key from `.env`
* Maintain `conversation_history` as an in-memory list
* Append every user message and assistant response to preserve context
* Allow the user to keep chatting until they type `exit`
* Use a chat completion model like `gpt-4o-mini`

## Deliverables

* `main.py` with a working chatbot
* `requirements.txt`
* `README.md` explaining overview, setup, and working

---

# Project 2: Automated Copywriting & Tone Transformer

## Goal

Build a Python script that takes a raw product description and generates professional marketing copy for different platforms and tones.

## Inputs

* Product Name
* Product Description
* Platform (LinkedIn, Instagram, Email)
* Tone (Professional, Friendly, Casual, Persuasive, Luxury)
* Temperature
* Top_P

## Requirements

* Build a dynamic prompt template using these variables
* Send the prompt to an LLM via OpenAI SDK
* Return platform-specific and tone-specific copy
* Keep code clean and modular

## Deliverables

* `main.py`
* `requirements.txt`
* `README.md`

---

# Project 3: Multimodal Image Generation Studio

## Goal

Build a Python image generation application that converts text prompts into AI-generated artwork.

## Inputs

* Prompt
* Image size / resolution
* Number of images

## Requirements

* Use OpenAI image generation API
* Generate image(s) from text
* Handle returned image output (URL or base64 if needed)
* Save generated images into `generated_images/`
* Display or clearly report saved file paths

## Deliverables

* `main.py`
* `requirements.txt`
* `README.md`

---

# Project 4: Intelligent Code Reviewer & Explainer

## Goal

Build a Python developer utility that reads a code file, analyzes it, identifies bugs, explains the code in plain language, and returns optimized code in markdown format.

## Inputs

* Path to a code file such as `.py`, `.js`, or `.java`

## Requirements

* Read the raw code file as a string
* Detect language based on file extension
* Use a structured system prompt to force output in this markdown format:

# Bug Report

* ...

# Plain Language Explanation

* ...

# Optimized Code

```language
...
```

* Save the generated review output in `outputs/review_report.md`

## Deliverables

* `main.py`
* `requirements.txt`
* `README.md`
* `sample_buggy_code.py`

---

# Root README Requirements

Create a top-level `README.md` that presents this repository as an **AI Projects Portfolio** and includes:

* Introduction
* Short overview of all 4 projects
* Folder structure
* Technologies used
* Setup instructions
* How to run each project
* Learning outcomes
* Future enhancements

---

# Coding Rules

* Use clean Python code with functions
* Add comments where useful
* Use environment variables for API keys
* Include basic error handling
* Keep each project self-contained in its own folder
* Add `.env.example` files instead of real secrets
* Make README files professional and student-portfolio friendly

Generate all starter files and code for the repository in one pull request.
