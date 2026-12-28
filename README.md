# ClearScope — BriefReady

### Clearer requests. Better decisions. Stronger projects.

A project can go wrong before development even begins. Sometimes the client knows what they want, but the important details are missing from the conversation.

I built **BriefReady** to address that gap.

It takes a client's project request and turns it into an organised, editable draft brief. It separates what the client has clearly confirmed from what is still unclear and what needs to be discussed before the work begins.

Every review point is connected to the client's original words, helping users understand why something has been classified a certain way.

**Live Product:** [https://clearscope-briefready.onrender.com](https://clearscope-briefready.onrender.com)

Try the application using the **Try a sample** button.

## What BriefReady Can Do

- **Request Analysis:** Paste a client's request and see the original text highlighted alongside the review points.
- **Confirmed Requirements:** Identify details the client has clearly communicated.
- **Unclear Requirements:** Highlight vague language and identify what needs clarification.
- **Source Quote Validation:** Reject AI suggestions that cannot be matched to the client's original wording.
- **Missing Decisions:** Identify important information that has not yet been provided.
- **Deliverables Checklist:** Organise expected project work into a checklist.
- **Client Questions:** Generate questions to resolve unclear requirements and missing decisions.
- **Editable Draft:** Edit review points and the generated project brief.
- **Copy Options:** Copy the complete brief or the client questions.
- **Fallback Analysis:** Fixed validation rules continue to work when AI is unavailable.

## Built Around a Practical Problem

The idea behind ClearScope is simple: don't start a project by making assumptions.

A vague deadline, an undefined budget or an incomplete feature description might seem like a small detail. But those gaps can create confusion later.

BriefReady helps bring those details forward, so the user can have a clearer conversation with the client before committing to the work.

## Technology Stack

| Layer           | Technology            |
| --------------- | --------------------- |
| Frontend        | HTML, CSS, JavaScript |
| Backend         | Python, FastAPI       |
| Data validation | Pydantic              |
| AI integration  | Groq API              |
| Hosting         | Render                |
| Version control | Git, GitHub           |

## Run Locally

Clone the repository:

```powershell
git clone https://github.com/Dhrumil99-soni/clearscope-briefready.git
cd clearscope-briefready
```

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

Configure your Groq API key:

```powershell
$env:GROQ_API_KEY="your_key"
```

Start the application:

```powershell
python -m uvicorn app:app --reload
```

Open the application:

```text
http://127.0.0.1:8000
```

## Run Tests

Install pytest and run the tests:

```powershell
python -m pip install pytest
python -m pytest
```

## Privacy

BriefReady does not require user accounts or maintain a project database. Email addresses and phone numbers detected in submitted requests are masked before the AI request is sent.

The application does not intentionally log the original client request text.

## What's Next?

Three major improvements planned for Round 3:

1. **Client reply workflow:** The client answers the open questions in one message; the brief updates, quotes the reply and logs the change.
2. **Contradiction and scope-change check:** Flags conflicting statements, and new requests that fall outside the agreed brief.
3. **Hinglish requests:** Handles mixed Hindi and English messages, keeping quotes in the client’s wording.

## Project Links

- **Live Application:** [https://clearscope-briefready.onrender.com](https://clearscope-briefready.onrender.com)
- **GitHub Repository:** [https://github.com/Dhrumil99-soni/clearscope-briefready](https://github.com/Dhrumil99-soni/clearscope-briefready)

---

**ClearScope — Built to turn unclear conversations into clearer project beginnings.**

## AI Use

The application code, tests, README and project PDF were prepared with significant help from AI assistants, including Claude by Anthropic. The product calls the openai/gpt-oss-120b model through Groq. The team set up the accounts, deployed the app and tested it by hand.
