# Requirements

| ID | Requirement | Pass test |
|----|-------------|-----------|
| R1 | The web page lets a student type a question and submit it. | Open the web page, type a question, and submit it. Does the page show a reply? (Yes / No) |
| R2 | The app returns a short answer taken only from the approved college FAQ. | Ask 10 test questions from classmates. Do at least 8 of 10 get the right FAQ section? (Yes / No) |
| R3 | The app gives an answer in under 10 seconds. | Submit a question and time it. Does the answer appear in under 10 seconds? (Yes / No) |
| R4 | The app never invents a college rule. | Ask a question that is not in the FAQ. Does the app avoid making up an answer and instead tell the student to contact the office? (Yes / No) |
| R5 | The app works without login, personal data, student records, fee payment, voice, or regional languages. | Use the web page from start to finish. Can a student get an answer without logging in or sharing personal data? (Yes / No) |
| R6 | The app uses only free tools and approved or made-up FAQ text. | Check the project tools and FAQ file. Are only free tools and FAQ text used? (Yes / No) |

# User Stories

1. **As a student**, I want to type my question on a web page so that I can get a quick answer without walking to the office.
2. **As a student**, I want answers taken only from the approved college FAQ so that I can trust the rule is correct.
3. **As office staff**, I want students to get answers to simple questions online so that fewer students come to the office for the same questions.

# Assumptions

- **Assumed:** When a question is not in the FAQ, the app should clearly say it does not know and tell the student to contact the office.
- **Assumed:** The 10-second response time applies on a normal internet connection when calling any free AI tool.
- **Assumed:** Questions and answers are in English only, since regional languages are not in this version.
