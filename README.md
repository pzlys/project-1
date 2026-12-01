# My AI Assistant

Your personal AI assistant for the AI Engineer Bootcamp (Project 1).

These three steps take you from a fresh copy of this repository to an assistant you can chat with. The setup guide your instructor shared has the same steps with screenshots, and it also covers getting an API key and putting your app online.

## 1. Open it in a Codespace

A Codespace is a code editor that runs in your browser, with everything this project needs already installed.

If you are looking at the starter and have not made your own copy yet, do that first: click **Use this template**, then **Create a new repository**. Name it `personal-ai-assistant` and leave it public.

1. On your repository's page, click the green **Code** button.
2. Open the **Codespaces** tab.
3. Click **Create codespace on main**.

The editor opens in a new tab and finishes setting up in about two minutes.

Coming back another day? Your Codespace keeps your work. Open the same one again at [github.com/codespaces](https://github.com/codespaces). You do not need to create a new one.

## 2. Add your API key

You need an API key. The setup guide shows how to get one from OpenRouter, which the class uses by default. A key from another provider works too: see [Using a different provider](#using-a-different-provider).

1. Click in the terminal at the bottom of the editor.
2. Type `python setup_check.py` and press Enter.
3. When it asks for a key, paste your key and press Enter. Nothing appears while you paste. That is on purpose.
4. Wait for "All set!"

The check saves your key in a file named `.env`, along with the provider's address and the model name, and sends the model one test message. Git ignores `.env`, so your key is never uploaded. Never paste your key into a `.py` file.

To replace your key later, run `python setup_check.py --new-key`.

## 3. Run the app

In the terminal, type this and press Enter:

```
streamlit run streamlit_app.py
```

Your assistant opens in a new browser tab. If your browser blocks the pop-up, click **Open in Browser** in the message at the bottom right. Say hi to it.

To stop the app, click in the terminal and press Ctrl+C. To start it again, run the same command.

To make the assistant your own, edit Part 1 at the top of `streamlit_app.py`: the title and the system prompt. Save the file, then click **Rerun** at the top of the app's page.

## Using a different provider

Your `.env` file holds three lines, and they are the only place the key, the provider and the model are set:

```
LLM_API_KEY=your-key
LLM_BASE_URL=https://openrouter.ai/api/v1
LLM_MODEL=google/gemma-4-26b-a4b-it:floor
```

To switch provider, type `python setup_check.py --switch` and answer the three questions. You can also edit the three lines yourself, then run `python setup_check.py` to test them.

- All three change together. A key from one provider does not work at another provider's address, and model names are different at every provider.
- Your provider's documentation gives its base URL for the OpenAI-compatible API, and its model names.
- Your deployed app reads the same three values from its secrets. When you switch, change all three there too.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| GitHub won't create a Codespace | Confirm your email address from GitHub's message, then try again. |
| The setup check says the key wasn't accepted | Copy the key again, run `python setup_check.py --new-key`, and paste it. |
| The setup check says the model is busy | Wait a minute and run it again. |
| `KeyError: 'LLM_API_KEY'`, `'LLM_BASE_URL'` or `'LLM_MODEL'` when you run the app | Your `.env` is missing a line. Run `python setup_check.py` once and it adds it. |
| The app's page is blank, or says github.com refused to connect | It opened inside the editor. Open the **Ports** tab next to the terminal, hover over port 8501, and click the globe icon to open it in a new browser tab. |
| You clicked the Run button and no app opened | Streamlit apps start from the terminal. Use the command in step 3. |
| Something else | Post the exact error message in Discord. |

## What's in this repository

| File | What it is |
| --- | --- |
| `streamlit_app.py` | Your assistant. This is the file you will change the most. |
| `first_call.py` | The smallest possible call to the model. Run it with `python first_call.py`. |
| `setup_check.py` | Saves your API key, provider and model to `.env`, and checks that you can reach the model. |
| `requirements.txt` | The Python packages the project uses. Your Codespace installs them for you. |

Files for later milestones. You will use these in class, so you can leave them alone until then.

| File | Milestone | What it is |
| --- | --- | --- |
| `experiment.py` | 2. Prompt experiments | Compares two system prompts on the same messages. Run it with `python experiment.py`. |
| `experiments.md` | 2. Prompt experiments | Where you write down each experiment and your winning prompt. |
| `rubric.md` | 3. Rubric | Where you write the criteria for a good reply. |
| `collect_replies.py` | 3. Rubric | Saves five replies from your assistant to `replies.md`, so two people can score the same text. Run it with `python collect_replies.py`. |
| `scores.md` | 3. Rubric | Your scores and a second person's scores for those five replies. |

As your project grows, make this README your own: say what your assistant does, link to your live app, and note where an AI assistant helped you.
