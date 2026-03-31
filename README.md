# NuroZA Video API — Quick Start

Generate on-demand, AI-powered video explanations directly from your Python environment using the NuroZA API.

This repo contains a working example script to get you up and running in minutes.

---

## What This Does

The script sends a prompt to the NuroZA API and returns a fully generated explanatory video — complete with a hosted URL, duration, and session ID. No video editing. No static content. Just describe what you want explained and the API does the rest.

---

## Prerequisites

- Python 3.7+
- A NuroZA API key (see Step 1 below)

---

## Setup

### 1. Get Your API Key

Go to [https://www.nuroza.co.za/static/api_dashboard.html](https://www.nuroza.co.za/static/api_dashboard.html) and create your API key.

> ⚠️ Copy and save your key immediately — you will not be able to view it again after leaving the page.

---

### 2. Clone This Repo

```bash
git clone https://github.com/Asogev/nuroza-video-api.git
cd nuroza-video-api
```

---

### 3. Install the NuroZA SDK

```bash
pip install git+https://github.com/Kukhokuhle/nuroza-python.git#subdirectory=nuroza_sdk
```

---

### 4. Add Your API Key

Open `test_nuroza_api.py` and replace the placeholder with your key:

```python
client = NuroClient(api_key="nuro_sk_YOUR_KEY_HERE")
```

---

### 5. Run the Script

```bash
python test_nuroza_api.py
```

You should see output like this:

```
Generating video, please wait...
Done!
Video URL      : https://...
Duration       : 3.42 mins
Session ID     : abc123xyz
```

---

## Customising Your Video

You can modify the following parameters in the script to generate any explanation you need:

| Parameter    | Description                                      | Example                          |
|-------------|--------------------------------------------------|----------------------------------|
| `title`      | The title of the video                           | `"How Shazam Works"`             |
| `objectives` | What the video should explain                    | `"Explain how Shazam identifies songs..."` |
| `level`      | The complexity level of the explanation          | `"University Level"`, `"High School"` |
| `duration`   | Target video length                              | `"3-5 minutes"`, `"1-2 minutes"` |
| `tone`       | The tone of delivery                             | `"friendly and encouraging"`, `"formal"` |

---

## Error Handling

The script handles the following errors out of the box:

| Error                    | Meaning                                          |
|--------------------------|--------------------------------------------------|
| `AuthenticationError`    | Your API key is invalid — check your dashboard   |
| `InsufficientCreditsError` | Your account is out of minutes — top up to continue |
| `APIError`               | Something went wrong on the API side             |

---

## Want to Go Further?

This is the Beta release of the NuroZA API. If you're building a platform and want to embed video generation directly into your product, reach out to asonele.gevenga@nuroza.co.za or kuhle.tsengwa@nuroza.co.za or DM us on LinkedIn.

---

## License

MIT
