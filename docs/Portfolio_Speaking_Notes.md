# Joshua Johnson — Portfolio Speaking Guide

Draft for rehearsal. Use your own wording and describe only the contributions you personally made. This guide includes seven projects. A full walkthrough can run about 8–10 minutes with a short video clip. If the interviewer gives less time, lead with the chatbot and handyman workflow, then ask which project they would like to explore.

## Opening — about 20 seconds

“I'm Joshua Johnson, an MIS student at Baylor with a minor in political science. My experience includes legal work, insurance, student leadership, and collegiate athletics. This portfolio shows how I've explored AI and web development to support practical tasks, from finding service opportunities to organizing information and creating media.”

## NBLSA Service Chatbot — about 45 seconds

“As service chair, I wanted to make it easier for our pre-law chapter to find volunteer opportunities. I built a chatbot in Chatbase using McLennan Community College's public Waco service calendar, our NBLSA calendar, and chapter planning documents. I've actually used it for my service work. In this example, someone asks for afternoon opportunities around Waco. The bot gives suggestions and explains which event details need confirmation. Setup was straightforward, and it showed me how accessible AI tools could support a real responsibility I already had.”

Show the screenshot, then open the live demo if time permits. A sample question is “What service opportunities are available around Waco?” Live answers may differ as event dates and sources change.

If asked about accuracy, explain which sources you supplied and the need to confirm event details. Do not claim a measured accuracy rate or measured time savings.

## Ace Handyman — about 60 seconds

“This workflow automates the steps between receiving a service request and sending a customer a useful response. It has agents for intake, pricing, scheduling, and communication. It reads information from Google Sheets and sends the final email through Gmail. The sample lock-replacement request produced a $105 estimate, including an $85 base price and $20 travel fee. The urgent faucet request produced a $250 estimate, including a $100 urgency fee. Both emails include three tentative appointment options.”

Point to the workflow from left to right, then show the output emails. The date-format issue from earlier project work is a useful challenge to discuss if it matches your recollection. Explain that consistent data between stages matters. The samples propose appointment times and request a reply.

If asked what you would improve, discuss consistent email formatting and further validation of dates and prices. Some sample messages display literal Markdown asterisks. Avoid claiming calendar bookings or measured labor savings.

## Job Search Agent — about 45 seconds

“This agent connects a conversational input to job data and organizes the results in Google Sheets. It includes a chat model, memory, an API request, a structured output parser, and JavaScript processing. The sample sheet shows internship listings with titles, companies, locations, salary fields, and application links. The goal was to make opportunities easier to review in one place. Troubleshooting included the API connection and making sure the processing step handled all the returned items.”

Show the workflow and sheet. You identified this as your LangChain assignment. The screenshot shows n8n's AI Agent interface. The public page names the observed tools. If asked for the exact LangChain configuration or version, refer to the actual assignment or export when available.

## The Bhojwaninator — about 60 seconds plus a video excerpt

“Our group created a movie concept, trailer, and posters for Bhojwaninator: AI Principles and Annihilation. It's a fictional Waco-based story with science-fiction comedy and apocalyptic thriller elements. I handled the music, assembled the video in CapCut, generated Google Veo clips for fighting scenes and full-body movement, and helped with the script. We used Gemini for most posters, ChatGPT to refine prompts, and AI features in Canva and CapCut.”

“The hardest part was getting AI to produce what I pictured. Specific prompts helped, but too much detail sometimes caused unnatural results. I also found that repeated back-and-forth revisions could move a clip further from the original idea. My main lesson was the importance of a clear initial prompt.”

Play a short excerpt or the 37-second trailer. Show one poster. Describe music selection or handling accurately; original music composition has not been established.

## Animal Classification — about 60 seconds

“This is an AI-assisted rebuild using my course datasets. The program uses a decision tree in Python to predict one of seven animal groups from 16 traits, such as milk production, feathers, fins, and leg count. The original file contains 101 labeled rows. We found that the supplied prediction inputs repeat patterns in training, so the rebuild uses a separate evaluation split of distinct patterns.”

“The model learned from 44 patterns and correctly classified 12 of 15 held-out patterns, giving 80% accuracy. A baseline that always predicted the most common training class scored about 33%. The final program also generated all 36 requested predictions. The lesson I'd highlight is that evaluation design matters as much as the reported score.”

Show the accuracy chart, then the confusion matrix. A decision tree learns feature-based decisions from labeled examples. Explain that 15 examples is a small evaluation set. Errors were Reptile to Amphibian, Invertebrate to Bug, and Bug to Invertebrate. The animal name is not a model input. The final tree diagram comes from retraining on all supplied labeled rows after recording the holdout result.

If asked about your contribution, explain that you provided the course data and requested the rebuild, and AI generated and tested the implementation. Add the review or modifications you personally complete.

## Learning Log — about 45 seconds

“Learning Log was my first Django web application. It lets users organize learning into topics and entries and manage their information through account access. The project helped me work through the connection between models, views, templates, forms, and authentication. We fixed problems with saving and editing information, login and registration, and deployment. I learned to follow a user action through the application to understand where something was failing.”

You confirmed this is the project used for the Campus SkillSwap requirement under your own project name. Use the Learning Log title while explaining its actual features. Open the Render link if it is ready. A successful prior deployment does not establish that the current deployment is live.

## Courtline — about 45 seconds

“Courtline is my Django pickleball league website. It brings schedules and standings into one place, with player registration, join-code participation, and league administration. We also worked on score approval so submitted results could be reviewed. This project required a lot of troubleshooting across models, templates, account flows, and deployment. It taught me how connected the parts of an application are and why you need to test complete user flows.”

Open the demo and describe the features that are working in the deployed version. Discuss AI assistance honestly. Prioritize schedule and standings pages for a short walkthrough.

## Questions about the portfolio itself

**Why Django?**

The assignment calls for it. The portfolio uses Django models to store project records, views to load them, templates to render pages, and the built-in admin for authenticated editing.

**Where is the data stored?**

The initial seven records are seeded from a JSON content file into a database. Local development uses SQLite. The supplied Render configuration also uses SQLite with seeded initial content. A DATABASE_URL can connect PostgreSQL for persistent edits and accounts.

**How does the project filter work?**

The browser sends a query and category. A Django view filters the project records and renders matching cards. A no-results message helps the user recover from an empty search.

**How was AI used?**

Explain the role for each project. Chatbase supports the chatbot; models and tools power the automations; generative tools made media; the classifier learns from labeled tabular data. AI also assisted the portfolio implementation and the rebuilt classifier.

## Close — about 15 seconds

“These projects gave me experience connecting technology to practical needs and explaining its results. I'm especially interested in work that combines business understanding, clear communication, and technical problem-solving.”

## Before the interview

- Practice each explanation without reading it word for word.
- Know your personal contribution, input, output, and main lesson for each project.
- Check the live demo links shortly before presenting.
- Keep the portfolio's screenshots and video available if an external demo is slow.
- Confirm the time limit and shorten the walkthrough accordingly.
