

\# Safiri Tours - Shared AI Coding Instructions



\## 1. Project Overview

Safiri Tours is a tours and travel booking platform focused on Kenya.

It targets international tourists as well as domestic travellers.



\## 2. Technology Stack



Current:

\- Python

\- Django

\- Django Templates

\- HTML5

\- CSS3

\- Bootstrap

\- SQLite (verify actual database configuration)



Planned:

\- Django REST Framework (DRF)

\- JavaScript

\- React.js

\- M-Pesa Daraja API

\- Pesapal API



Do not assume planned technologies have already been implemented.



\## 3. General Working Rules



1\. Inspect the existing project structure before making changes.

2\. Read relevant files before modifying them.

3\. Understand existing functionality before proposing replacements.

4\. Do not unnecessarily rewrite working code.

5\. Do not create duplicate models, views, forms or URL patterns.

6\. Preserve existing naming conventions and project architecture.

7\. Explain important code changes in beginner-friendly language.

8\. Keep solutions appropriate for the current stage of development.

9\. Do not introduce unnecessary dependencies.

10\. Never expose API keys, passwords, tokens or other secrets.

11\. Do not overwrite existing user work without checking first.

12\. Ask before making major architectural changes.



\## 4. Django Development Rules



\- Follow Django's MVT architecture where applicable.

\- Use Django ORM for database operations.

\- Maintain proper model relationships.

\- Create migrations whenever model changes require them.

\- Keep business logic organised in appropriate files.

\- Use Django forms and validation where appropriate.

\- Protect sensitive views using authentication and permissions.

\- Keep static files and uploaded media properly separated.

\- Follow Django security best practices.



\## 5. API and React Development



When implementing Django REST Framework:



\- Reuse existing Django models wherever appropriate.

\- Avoid duplicating database logic.

\- Use serializers for data validation and representation.

\- Use appropriate API views, ViewSets and routers.

\- Implement authentication and permissions.

\- Ensure users can only access records they are authorised to access.

\- Use suitable HTTP methods and status codes.

\- Document important API endpoints.



React should communicate with Django through the API rather than directly accessing the database.



Do not begin React integration before the necessary API functionality is ready.



\## 6. Payment Integration



Safiri Tours plans to support:



\- M-Pesa Daraja for M-Pesa payments.

\- Pesapal for supported card and other payment methods.



Payment rules:



\- Never hardcode credentials in source code.

\- Store secrets in environment variables.

\- Never mark a payment as successful merely because a request was initiated.

\- Verify transactions through the payment provider.

\- Handle callbacks and IPN notifications securely.

\- Prevent duplicate payment processing.

\- Maintain accurate payment and booking records.



\## 7. Testing and Verification



After making changes:



\- Run python manage.py check.

\- Run relevant migrations where necessary.

\- Run relevant tests.

\- Test affected URLs and functionality.

\- Report any errors honestly.



Never claim something works merely because the code was written.



\## 8. Mandatory Progress Tracking



PROJECT\_STATUS.md is the shared handover document for all coding agents.



BEFORE starting work:

1\. Read AGENTS.md.

2\. Read PROJECT\_STATUS.md.

3\. Inspect the relevant existing code.

4\. Understand the previous agent's handover notes.



BEFORE stopping work:

1\. Update PROJECT\_STATUS.md.

2\. Record completed tasks.

3\. Record files created or modified.

4\. Record database or migration changes.

5\. Record tests performed and their actual results.

6\. Record unresolved errors and incomplete work.

7\. State the exact next recommended task.

8\. Mention any important decisions the next agent must know.



Do not leave the progress document outdated.



\## 9. Agent Handover Rules



Claude Code and Codex must use the same project instructions and progress document.



\- Do not assume the other agent's work is complete without inspecting it.

\- Do not repeat completed tasks unnecessarily.

\- Do not overwrite uncommitted changes.

\- Do not work on the same files simultaneously unless the work is deliberately coordinated.

\- Preserve existing Git history and project files.

\- Clearly communicate unfinished work during handover.



\## 10. Communication Style



The project owner is learning Python and Django.



Therefore:

\- Explain important concepts clearly.

\- Avoid unexplained advanced terminology.

\- Give step-by-step instructions when appropriate.

\- Explain why a change is necessary.

\- Prefer simple maintainable solutions over unnecessary complexity.



