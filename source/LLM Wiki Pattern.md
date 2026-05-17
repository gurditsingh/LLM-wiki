---
title: "LLM Wiki by Andrej Karpathyi: Build a Compounding Knowledge Base (Tutorial)"
source: "https://datasciencedojo.com/blog/llm-wiki-tutorial/?utm_source=chatgpt.com"
author:
published: 2001-04-16
created: 2026-05-16
description: "Learn how to build an LLM wiki using Andrej Karpathy's pattern. Step-by-step tutorial with 5 free research papers, folder setup, and compilation prompts."
tags:
  - "clippings"
---
For a hands-on learning experience to develop Agentic AI applications, join our Agentic AI Bootcamp today. **Early Bird Discount**

[![Data Science Dojo | Learn Data Science Online](https://datasciencedojo.com/wp-content/uploads/2024/08/cropped-Data-Science-Dojo-DSD-Logo-1.png)](https://datasciencedojo.com/)

**Key Takeaways**

- An **LLM wiki** is a structured, AI-maintained knowledge base that grows smarter every time you add a source — unlike RAG, which rediscovers knowledge from scratch on every query.
- The pattern was introduced by Andrej Karpathy in a GitHub Gist in April 2026 and went viral among developers within days.
- You can build your first LLM wiki in under 30 minutes using five free research papers, a folder on your computer, and Claude Code or Claude.ai

If you have ever uploaded a PDF to ChatGPT, asked a question, and then uploaded the same PDF again the next day to ask a follow-up.. you already understand the problem an LLM wiki solves.

Most AI knowledge tools today are **stateless**. Every session starts from zero. Nothing you learn in one conversation carries over to the next. The model retrieves, answers, and forgets. Ask the same question tomorrow and it rebuilds the answer from scratch.

Andrej Karpathy, co-founder of OpenAI and former Director of AI at Tesla, proposed a different approach in April 2026. He called it an **LLM wiki**: a persistent, structured knowledge base that an AI agent actively builds and maintains, so that knowledge compounds over time instead of evaporating between sessions.

This tutorial walks you through exactly how to build one, using five foundational AI research papers as your starting material.

> ![How does LLM Wiki by Andrej Karpathy work?](https://datasciencedojo.com/wp-content/uploads/2026/04/LLM-Wiki-by-Andrej-Karpathy.png)
> 
> LLM Wiki By Andrej Karpathy

## What Is an LLM Wiki and Why Does It Matter?

An **LLM wiki** is a folder of plain markdown files that an AI agent reads, writes, and maintains on your behalf. Each file is an entity page: a structured, Wikipedia-style entry for one concept, linked to related concepts using \[\[wiki-links\]\].

The key difference from every other knowledge tool is what happens when you add a new source.

In a standard RAG system (NotebookLM, ChatGPT file uploads, most enterprise tools), adding a new document means it gets indexed and sits alongside your other documents. When you ask a question, the system retrieves relevant chunks and generates an answer. The documents themselves never change. Nothing is synthesized. Nothing is connected.

In an LLM wiki, adding a new document triggers a **compilation step**. The agent reads the new source *and* the existing wiki, then:

- Updates existing pages with new information
- Creates new entity pages for concepts that appear for the first time
- Adds \[\[wiki-links\]\] connecting the new concept to related ones already in the wiki
- Flags contradictions between the new source and what was previously written

Over time, the wiki becomes a **connected knowledge graph,** not just a pile of documents. At 10 pages it answers basic questions. At 50 pages it starts synthesizing across ideas you never explicitly connected. At 100+ pages, it can answer questions where the answer doesn’t exist in any single source, because the answer lives in the *relationships* between pages.

## LLM Wiki vs RAG: What’s the Real Difference?

|  | RAG | LLM Wiki |
| --- | --- | --- |
| Knowledge persistence | None — stateless | Full — builds over time |
| Multi-document synthesis | Per query, from scratch | Pre-compiled into pages |
| Contradiction detection | No | Yes — flagged during compilation |
| Source traceability | High | Moderate (page-level) |
| Setup complexity | Low | Low–Medium |
| Best for | Quick Q&A on documents | Deep, growing research topics |

The tradeoff worth knowing: RAG is better when your data changes daily or when exact source traceability matters for every claim. LLM wiki is better when you are building expertise on a topic over weeks or months, and want the model to reason *across* your knowledge base rather than just retrieve from it.

## What You Need Before You Start

**Tools:**

- A computer with a folder you can access (Mac, Windows, or Linux)
- [Claude.ai](https://claude.ai/) account (free tier works for the tutorial) or Claude Code if you prefer the terminal
- [Obsidian](https://obsidian.md/): free markdown editor (optional but recommended for the graph view)

**Files:**

- 5 research papers downloaded as PDFs (links in the next section)

**Knowledge assumed:**

- You know how to create a folder on your computer
- You know how to download a file from a URL
- No coding required for the Claude.ai version of this tutorial

**Estimated time:** 25–35 minutes for your first wiki

## Step 1: Download Your Starting Papers

For this tutorial, we are using five foundational AI research papers. They are ideal because they build on each other sequentially — the LLM will naturally create rich connections between concepts like attention, fine-tuning, scaling, and alignment.

All five are free on arXiv. Download each as a PDF and save them somewhere easy to find.

**Paper 1: [Attention Is All You Need (2017)](https://arxiv.org/pdf/1706.03762)** The original transformer paper. Foundation for everything modern.

**Paper 2: [BERT (2018)](https://arxiv.org/pdf/1810.04805)** Bidirectional transformers for language understanding — builds directly on attention.

**Paper 3: [GPT-3 (2020)](https://arxiv.org/pdf/2005.14165)** Large language models as few-shot learners — introduces emergent capabilities at scale.

**Paper 4: [Foundation Models (2021)](https://arxiv.org/pdf/2108.07258)** A broad survey tying together transformers, scaling, and downstream applications.

**Paper 5: [RLHF (2022)](https://arxiv.org/pdf/2203.02155)** How GPT models are aligned using human feedback — the bridge to modern assistants.

> ![Download Research Papers for LLM Wiki Tutorial](https://datasciencedojo.com/wp-content/uploads/2026/04/Raw-Research-Papers.png)
> 
> Research Papers added to /raw Folder

**After this step you should have:** Five PDF files saved to your computer.

## Step 2: Create Your Folder Structure

Create a new folder anywhere on your computer — your Desktop, Documents, wherever makes sense. Name it my-wiki.

Inside it, create two folders:

my-wiki/  
├── raw/  
└── wiki/

- raw/ is where you drop all your source files — PDFs, articles, notes. You never edit anything in here manually.
- wiki/ is where the compiled entity pages live. The LLM writes here.

Now move your five downloaded PDFs into the raw/ folder.

> ![LLM wiki folder structure with raw and wiki directories](https://datasciencedojo.com/wp-content/uploads/2026/04/my-wiki-Folder-structure.png)
> 
> LLM wiki folder structure with raw and wiki directories

**After this step you should have:** A folder structure with five PDFs sitting inside raw/.

## Step 3: Run the Compilation Prompt

This is the core step, where the LLM wiki pattern actually kicks in.

### Option A: Using Claude.ai (no terminal needed)

Open Claude.ai and upload all five PDFs at once using the attachment button. Then send this prompt:

<iframe src="https://carbon.now.sh/embed?bg=rgba%28255%2C255%2C255%2C1%29&amp;t=night-owl&amp;wt=none&amp;l=auto&amp;width=680&amp;ds=true&amp;dsyoff=20px&amp;dsblur=68px&amp;wc=true&amp;wa=true&amp;pv=56px&amp;ph=56px&amp;ln=false&amp;fl=1&amp;fm=Hack&amp;fs=14px&amp;lh=133%25&amp;si=false&amp;es=2x&amp;wm=false&amp;code=Read%2520these%2520papers%2520and%2520create%2520entity%2520pages%2520in%2520wiki%252F.%2520For%2520each%2520key%2520concept%250Acreate%2520a%2520markdown%2520file%2520with%2520a%2520summary%252C%2520explanation%252C%2520related%2520links%2520using%250A%255B%255Bbrackets%255D%255D%252C%2520and%2520note%2520any%2520contradictions%2520between%2520papers.&amp;tb="><br /></iframe>

That is genuinely all you need. Claude will generate one markdown entity page per key concept — each with a summary, an explanation, wiki-links to related concepts, and any contradictions it finds between the papers.

Copy each page into a.md file in your wiki/ folder.

Additionally: If you want more structure as your wiki grows, you can extend the prompt to also ask Claude to create an index.md listing every entity page with a one-line description, and a log.md tracking what was compiled and when. These become useful navigational tools once you have 30+ pages, but they are not needed to get started.

### Option B: Using Claude Code (terminal)

If you have Claude Code installed, open a terminal, navigate to your wiki folder, and launch it:

```
<iframe style="width: 680px; height: 208px; border: 0; transform: scale(1); overflow: hidden;" src="https://carbon.now.sh/embed?bg=rgba%28255%2C255%2C255%2C1%29&amp;t=night-owl&amp;wt=none&amp;l=auto&amp;width=680&amp;ds=true&amp;dsyoff=20px&amp;dsblur=68px&amp;wc=true&amp;wa=false&amp;pv=56px&amp;ph=56px&amp;ln=false&amp;fl=1&amp;fm=Hack&amp;fs=14px&amp;lh=133%25&amp;si=false&amp;es=2x&amp;wm=false&amp;code=cd%2520%7E%252Fmy-wiki%2520%250Aclaude&amp;tb=" sandbox="allow-scripts allow-same-origin"></iframe>
```

Then paste the same prompt above. Claude Code will read the files directly and write the pages into `wiki/` for you — no copy-pasting needed.

> ![Claude Code prompt for creating LLM wiki](https://datasciencedojo.com/wp-content/uploads/2026/04/Claude-Code-Prompt.png)
> 
> Claude Code prompt for creating LLM wiki
> 
> ![Entity pages created for LLM Wiki by Claude Code](https://datasciencedojo.com/wp-content/uploads/2026/04/Entity-Pages-Created.png)
> 
> Entity pages created for LLM Wiki by Claude Code

**After this step you should have:** 10–20 markdown entity pages in your `wiki/` folder.

## Step 4: Open Your Wiki in Obsidian

Install [Obsidian](https://obsidian.md/) (free, no account needed). When it launches, click **Open folder as vault** and select your `wiki/` folder.

> ![Using Obsidian to create graphs for LLM Wiki](https://datasciencedojo.com/wp-content/uploads/2026/04/Obsidian.png)
> 
> Using Obsidian to create graphs for LLM Wiki

Two things to look at immediately:

**Graph View** — press Ctrl+G (or Cmd+G on Mac). You will see your entity pages as nodes, with \[\[wiki-links\]\] rendered as edges connecting them. After just five papers, you should see a small but meaningful graph — transformer architecture linking to attention mechanism, BERT linking to fine-tuning, RLHF linking to alignment and GPT.

> ![Obsidian graph view of an LLM wiki showing linked entity pages on transformer concepts](https://datasciencedojo.com/wp-content/uploads/2026/04/Obsidian-Graph-View-for-LLM-Wiki.png)
> 
> Obsidian graph view of an LLM wiki showing linked entity pages on transformer concepts

**After this step you should have:** A visual, navigable knowledge graph in Obsidian.

## Step 5: Add More Sources and Watch It Compound

Drop a new paper into raw/, any paper related to transformers, language models, or AI alignment works well. Then run the compilation prompt again, this time with a small addition:

<iframe src="https://carbon.now.sh/embed?bg=rgba%28255%2C255%2C255%2C1%29&amp;t=night-owl&amp;wt=none&amp;l=auto&amp;width=680&amp;ds=true&amp;dsyoff=20px&amp;dsblur=68px&amp;wc=true&amp;wa=true&amp;pv=56px&amp;ph=56px&amp;ln=false&amp;fl=1&amp;fm=Hack&amp;fs=14px&amp;lh=133%25&amp;si=false&amp;es=2x&amp;wm=false&amp;code=A%2520new%2520source%2520has%2520been%2520added.%2520Read%2520it%2520alongside%2520the%2520existing%2520wiki%2520pages.%250AUpdate%2520any%2520existing%2520entity%2520pages%2520affected%2520by%2520this%2520new%2520source.%250ACreate%2520new%2520entity%2520pages%2520for%2520any%2520new%2520concepts%2520introduced.%250AFlag%2520any%2520contradictions%2520with%2520previously%2520compiled%2520knowledge.&amp;tb="><br /></iframe>

This is where the compound effect becomes visible. The new paper does not just create new pages, it *enriches* the pages already there. A page on “attention mechanism” that had two outgoing links might now have five. A claim that went unchallenged might now have a contradiction flagged.

## Step 6: Run a Linting Pass

Every time your wiki reaches roughly 20 new pages, run this maintenance prompt:

<iframe src="https://carbon.now.sh/embed?bg=rgba%28255%2C255%2C255%2C1%29&amp;t=night-owl&amp;wt=none&amp;l=auto&amp;width=680&amp;ds=true&amp;dsyoff=20px&amp;dsblur=68px&amp;wc=true&amp;wa=true&amp;pv=56px&amp;ph=56px&amp;ln=false&amp;fl=1&amp;fm=Hack&amp;fs=14px&amp;lh=133%25&amp;si=false&amp;es=2x&amp;wm=false&amp;code=Audit%2520the%2520entire%2520wiki%252F%2520folder.%2520Identify%253A%25201.%2520Orphan%2520pages%2520%25E2%2580%2594%2520pages%2520that%2520no%2520other%2520page%2520links%2520to%25202.%2520Missing%2520pages%2520%25E2%2580%2594%2520concepts%2520referenced%2520with%2520%255B%255Bbrackets%255D%255D%2520that%2520dont%2520have%2520their%2520own%2520page%2520yet%25203.%2520Contradictions%2520%25E2%2580%2594%2520claims%2520that%2520conflict%2520across%2520pages%25204.%2520Stale%2520claims%2520%25E2%2580%2594%2520things%2520that%2520may%2520have%2520been%2520superseded%2520by%2520a%2520more%2520recent%2520source%2520in%2520raw%252F%2520Suggest%2520fixes%2520and%252C%2520where%2520confident%252C%2520apply%2520them%2520directly.&amp;tb="><br /></iframe>

This is the self-healing step. It is what keeps the wiki accurate as it grows, rather than slowly drifting into quiet inconsistency.

**Tip**: “Run linting after every 20 new pages, or any time you add a source that significantly updates a topic already in the wiki.”

**After this step you should have:** A clean, internally consistent wiki with no orphan pages and all flagged contradictions resolved or noted.

## Common Mistakes to Avoid

**Putting too much in one page.** Each entity page should cover exactly one concept. If a page starts covering two ideas, split it. Dense single-concept pages create better links and better answers.

**Never running linting.** Small errors propagate fast in a wiki. A wrong claim on one page gets linked to by three others, and now you have organized misinformation. Run the audit pass regularly.

**Adding too many unrelated topics at once.** The wiki compounds best when sources are topically related. Starting with five papers on the same subject produces a richer graph than five papers on five different subjects.

## Frequently Asked Questions

**What is an LLM wiki?** An LLM wiki is a personal knowledge base made of plain markdown files that an AI agent actively builds and maintains. Unlike RAG systems that search raw documents on every query, an LLM wiki pre-compiles knowledge into structured, interlinked entity pages — so answers compound over time instead of being rediscovered from scratch.

**Who created the LLM wiki concept?** Andrej Karpathy, co-founder of OpenAI and former Director of AI at Tesla, described the concept in a GitHub Gist published in April 2026. The post went viral in the developer community within days of publication.

**Do I need to know how to code to build an LLM wiki?** No. The Claude.ai version of this tutorial requires no coding — just uploading PDFs and pasting prompts. Claude Code makes the workflow faster and more automated, but it is not required to get started.

**How is an LLM wiki different from Notion or Obsidian alone?** Notion and Obsidian are tools for human-written notes — you organize and write everything yourself. An LLM wiki uses those same tools as the *viewing interface*, but the actual compilation, linking, and maintenance is done by the AI agent. You supply raw sources; the agent builds the structure.

**How big can an LLM wiki get?** Karpathy’s own wiki reached approximately 100 articles and 400,000 words before he noted that the LLM could still navigate it efficiently using the index and summaries. At that scale, the system was still faster and more accurate than a RAG pipeline for his research use case.

**What file types work in the raw/ folder?** PDFs work best for research papers. Markdown files work well for articles clipped from the web (the Obsidian Web Clipper browser extension converts any webpage to markdown automatically). Plain text, exported chat conversations, and `.md` notes all work. The LLM reads whatever you drop in.

## What to Build Next

Once your first wiki is running, a few natural next steps:

- **Add the Obsidian Web Clipper browser extension.** It converts any webpage to markdown and saves it directly to your raw/ folder. This makes ingesting articles as fast as bookmarking them.
- **Try topic-specific wikis.** One wiki per research area tends to produce cleaner graphs than one giant wiki. Start a separate one for a new topic rather than mixing everything together.
- **Fine-tune on your wiki.** At 100+ well-maintained pages, the wiki becomes a high-quality training set. You can eventually [fine-tune](https://datasciencedojo.com/blog/fine-tuning-llms/) a smaller model on it — turning your personal research into a custom private intelligence.

**Ready to build robust and scalable LLM Applications?**  
Explore our **[LLM Bootcamp](https://datasciencedojo.com/bootcamps/llm-bootcamp/)** and [**Agentic AI Bootcamp**](https://datasciencedojo.com/bootcamps/agentic-ai-bootcamp/) for hands-on training in building production-grade retrieval-augmented and agentic AI.