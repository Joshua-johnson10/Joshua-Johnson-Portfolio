# Joshua Johnson — Django Portfolio

A responsive portfolio with Home, About, Projects, seven project detail pages, Skills, Résumé, and Contact. Project records live in a Django model, with authenticated editing through the Django admin. Includes the supplied trailer, three extracted posters, workflow and result images, and the tested animal-classification download.

## Run locally

Use Python 3.12. Open the extracted Joshua_Portfolio folder in VS Code. Run the following in its terminal.

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_projects
python manage.py runserver
```

Open http://127.0.0.1:8000. The public pages need no account. To edit projects at /admin/, run `python manage.py createsuperuser` and choose your own credentials.

## Deploy to Render

Push the contents of this folder to a GitHub repository. A repository root should contain manage.py, requirements.txt, render.yaml, build.sh, and start.sh.

In Render, create a Blueprint from the repository to use render.yaml. Alternatively, create a Python Web Service with the following settings.

| Setting | Value |
|---|---|
| Build command | `bash build.sh` |
| Start command | `bash start.sh` |
| Python version | `3.12.12` |
| DJANGO_DEBUG | `0` |
| DJANGO_SECRET_KEY | A generated random secret |
| Health check | `/health/` |

Render supplies RENDER_EXTERNAL_HOSTNAME, which is added to allowed hosts and trusted CSRF origins. For a custom domain, set DJANGO_ALLOWED_HOSTS to its hostname. Never put credentials in the repository.

The supplied free-service configuration uses SQLite and recreates the initial seven entries during startup if the filesystem has reset. The initial content is maintained in content/projects.json. Existing database records are preserved when seeding runs again. For content changes in an existing database, edit through the admin interface; modifying the JSON only affects newly created entries. For persistent administrator edits and accounts across Render restarts or redeployments, connect a PostgreSQL database using DATABASE_URL. Database provisioning may have a cost and is not included in this configuration. Start commands apply migrations and seed missing entries before serving traffic.

## Project mapping

| Course requirement | Portfolio entry |
|---|---|
| Chatbot | NBLSA Service Chatbot |
| n8n Agent Workflow | Ace Handyman |
| LangChain Agent | Job Search Agent, identified by Joshua as this course assignment |
| Google AI Studio Media | The Bhojwaninator |
| scikit-learn Machine Learning | Animal Classification, AI-assisted rebuild |
| Campus SkillSwap Django | Learning Log, as clarified by Joshua |
| Additional project | Courtline |

The visible job-search evidence is an n8n AI Agent workflow. Its underlying LangChain configuration has not been inspected, so the public write-up names the visible tools. Learning Log is described according to its topics and entries functionality.

## Content decisions

Contact email and LinkedIn come from Joshua_Johnson_Resume_Updated(1).docx. The résumé page is a concise web adaptation with a print/save-PDF action. The saved résumé and conversation give different graduation dates, so an expected date is omitted pending confirmation. Home, About, and Skills use the user's supplied project and professional background. Learning Log and Courtline use labeled feature-overview visuals, with links to the actual applications. Their live deployments could not be verified from this environment. Workflow screenshots are displayed upright with CSS, preserving the original files.

Speaking notes are in docs/Portfolio_Speaking_Notes.md. They are separate from the public web pages. The full machine-learning source, data, outputs, and detailed explanation can be downloaded from that project's page.

## Verification

See docs/Verification.md for checks completed and remaining deployment steps. The project has no repository remote or live portfolio deployment yet.
