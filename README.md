# n8n Automation Templates

A collection of [n8n](https://n8n.io) automation templates for various platforms and services.

---

## Getting Started

1. **Install n8n**: Follow the [official n8n documentation](https://docs.n8n.io/hosting/) for installation options (Docker, npm, or n8n Cloud).

2. **Import a template**: 
   - Open n8n and go to **Workflows**
   - Click **Import from File**
   - Select any `.json` file from this repository

3. **Connect your accounts**. Select your own credentials in each node. Names such as `OpenAI account` are labels. Check every selection, especially when two accounts use the same service.

4. **Replace the setup values**. Search the JSON for `REPLACE_ME_` and `@example.invalid` before importing, or edit the corresponding fields in n8n. These are literal placeholders. They do not read environment variables. Keep credentials and secrets out of exported files.

5. **Test a copy**. Keep the workflow inactive. Review pinned data, webhooks, sub-workflows, recipient lists and write destinations. Use a test account and a single sample record before enabling any schedule or production trigger.

### What to configure

| Affected setting | What to do |
| --- | --- |
| File, folder, spreadsheet or database | Create or select your own resource. Share it with the integration. In each node, select the parent resource first, then the tab or table. Check headers and property types against the workflow notes and mappings. |
| `_ID` or `_URL` | Use the resource picker or enter the requested ID or full URL. Within one workflow, matching markers refer to the same selection. Numbered markers distinguish different resources. Check all occurrences, including triggers, filters and setup nodes. |
| Email, calendar and chat | Set sender, recipients, optional CC and sender filters separately. Select the calendar or channel you control. Check invitations and phone numbers before sending. |
| Agent instructions and filters | Set the meeting host, participant, store or keyword where indicated. Spotify matches the playlist owner's exact display name. Zoom uses the participant name in the transcript to select action items. |
| Templates with saved examples | Replace sample files and capture a fresh test event if pinned data is missing. A note or screenshot is optional. A source file used by a node must be supplied. |

In **AI Product Image Generator**, select an OpenAI credential in `HTTP Request1`. In **Venafi Cloud Slack Cert Bot**, select a VirusTotal credential in `VirusTotal HTTP Request`. In **Bitrix24**, configure your own application client ID and resolve the client secret privately at runtime. Capture a new test event for Bitrix24 or LINE. For the real-time meeting agent, configure your own transcription callback URL.

This collection includes adapted community workflows. Check the original source and reuse terms before redistributing a template.

---

## Repository Structure

```
my-n8n-templates/
├── AI-Agents-and-LLMs/          # OpenAI, LangChain, and LLM workflows
├── AI-Research-and-RAG/         # RAG, vector databases, and research automation
├── Apple-Integrations/          # Siri and Apple Shortcuts workflows
├── Database-and-Storage/        # PostgreSQL, MongoDB, Supabase, SQLite
├── DevOps/                      # Docker, Linux server automation
├── Discord/                     # Discord bot integrations
├── Docs/                        # PDF processing and document extraction
├── Email-Automation/            # Gmail, Outlook, IMAP automation
├── Forms-and-Surveys/           # n8n Forms and survey processing
├── Google-Drive-and-Sheets/     # Google Workspace integrations
├── Integrations/                # Various third-party integrations
├── Notion/                      # Notion workspace automation
├── Slack/                       # Slack bot and channel automation
├── Social-Media/                # X, Instagram, Reddit, social platforms
└── WhatsApp/                    # WhatsApp chatbot automation
```

---

## Categories

### AI Agents and LLMs
AI-powered workflows using OpenAI, LangChain, and various LLM providers.

| Template | Description |
|----------|-------------|
| Advanced AI Demo | Advanced AI capabilities demonstration |
| AI Agent Chat | Basic AI chat agent |
| AI Agent Web Scraper | AI agent for web scraping |
| AI Customer Feedback Sentiment | Sentiment analysis on customer feedback |
| AI Fitness Coach | Strava data analysis and personalized training |
| AI-Powered Email Automation | Email summarization and response with RAG |
| AI-Powered Social Media Amplifier | Amplifies social media presence using AI |
| And many more... | See folder for full list |

### AI Research and RAG
Research automation, vector databases, and retrieval-augmented generation.

| Template | Description |
|----------|-------------|
| AI Trading Chart Analyzer | Analyzes trading charts with Chrome extension and OpenAI |
| RAG Chatbot for Movie Recommendations | Qdrant and OpenAI for movie recommendations |
| Deep Research Agent | Self-hosted AI research agent with Apify and OpenAI |
| Perplexity Research to HTML | AI-powered content creation |
| Vector Database Analysis | Big data analysis for AI agents |
| And many more... | See folder for full list |

### Apple Integrations
Siri and Apple Shortcuts workflows.

| Template | Description |
|----------|-------------|
| Siri-Power-Up | Enhanced Siri capabilities |
| Siri-Email-Agent | Email management via Siri |
| Siri-Calendar-Agent | Calendar management via Siri |
| Siri-Contact-Agent | Contact management via Siri |
| Text-Automations-with-Apple-Shortcuts | Text-based automations |

### Database and Storage
Database integrations and data management.

| Template | Description |
|----------|-------------|
| Chat with PostgreSQL Database | Natural language database queries |
| MongoDB AI Agent | Intelligent movie recommendations |
| SQLite with LangChain | Natural language database queries |
| Supabase Operations | Insert, upsert, and retrieve operations |

### DevOps
Server automation and DevOps workflows.

| Template | Description |
|----------|-------------|
| Linux Update via Webhook | Trigger server updates via webhook |
| Docker Compose Controller | Start/stop Docker services via webhook |

### Discord
Discord bot and integration workflows.

| Template | Description |
|----------|-------------|
| Discord-AI-Powered-Bot | AI-powered message handling |
| Share-YouTube-Videos-with-AI-Summaries-on-Discord | Share videos with AI summaries |

### Documents and PDF
Document processing and extraction workflows.

| Template | Description |
|----------|-------------|
| Ask Questions About PDF | AI-powered PDF Q&A |
| Chat with PDF | Document chat with source citations |
| Invoice Data Extraction | LlamaParse and OpenAI extraction |
| PDF to Markdown | HTML to Markdown conversion |

### Email Automation
Email processing and automation workflows.

| Template | Description |
|----------|-------------|
| Auto-label Gmail | AI-powered email labeling |
| Compose Gmail Drafts | OpenAI-assisted draft replies |
| Suspicious Email Analysis | ChatGPT security analysis |
| Daily FT Market News | Financial news to Outlook |
| Human-in-the-Loop Response | AI email drafts with human review |

### Forms and Surveys
Form processing and survey automation.

| Template | Description |
|----------|-------------|
| Conversational Interviews | AI-powered interview forms |
| Qualifying Appointment Requests | AI qualification for appointments |

### Google Drive and Sheets
Google Workspace automation.

| Template | Description |
|----------|-------------|
| RAG Chatbot for Documents | Company document Q&A with Gemini |
| OpenAI Fine-Tuning | Automated model fine-tuning |
| Background Removal | Image background removal |
| Lead Qualification | GPT-4 lead scoring |
| Vision AI Scraper | Web scraping with Google Sheets and Gemini |

### Integrations
Various third-party integrations.

| Template | Description |
|----------|-------------|
| Zoom AI Meeting Assistant | Meeting summaries and task creation |
| GitLab Code Review | ChatGPT automatic code reviews |
| Linear Bug Classification | AI-powered bug routing |
| Todoist AI Organizer | AI task organization |
| Pinterest Analysis | AI content suggestions |
| And many more... | See folder for full list |

### Notion
Notion workspace automation.

| Template | Description |
|----------|-------------|
| Notion AI Assistant Generator | Custom AI assistant for Notion |
| Notion Knowledge Base | AI-powered knowledge retrieval |
| Competitor Research | Automated research with AI agents |
| Pinecone Integration | Vector store integration |

### Slack
Slack automation workflows.

| Template | Description |
|----------|-------------|
| Gemini Slack Bot | AI Slack bot with Google Gemini |
| IT Ops SlackBot | Knowledge base chat |
| Support Ticketing | Slack and Linear integration |
| Sentiment Analysis | Support issue sentiment tracking |

### Social Media
Social media automation workflows.

| Template | Description |
|----------|-------------|
| AI Tweet Generator with Scheduled Posting | Automated viral tweet generation |
| Instagram DM AI Agent | Manychat and OpenAI integration |
| Instagram Content Generator | Trend-based AI image generation |
| Reddit AI Digest | Curated Reddit content |
| BannerBear Automation | Social media banner creation |

### WhatsApp
WhatsApp chatbot automation.

| Template | Description |
|----------|-------------|
| AI-Meeting-Prep-to-WhatsApp | AI meeting preparation sent to WhatsApp |
| WhatsApp-Business-RAG-Chatbot | Business AI chatbot with OpenAI and Qdrant |
| WhatsApp-Multimedia-AI-Assistant | Handle text, audio, video, and images |
| WhatsApp-RAG-Chatbot-Starter | Beginner RAG chatbot template |

---

## Contributing

If you would like to contribute additional templates or suggest new categories, feel free to open an issue or pull request!
