# csc649-group-2-tomyam-restaurant-menu-recommendations

A menu recommendations chatbot for CSC649 group project.

## 👥 Team & Responsibilities

### 1. Project Leader
- **Member:** [MUHAMMAD AYISY THAQIF BIN MOHD AZMAN] ([@github-ayisythaqif](https://github.com/ayisythaqif))
- **Responsibilities:** Manages workflow, timeline, and roles. Leads the final presentation, compiles slides and evidence, and tests the model’s responses and documentation.
- **GitHub Deliverables:** Repository setup, issues/board management, `README.md`, documentation, and test questions (`/tests`).

---

### 2. Frontend Developer
- **Member:** [AHMAD SHAHRUWARDHI BIN JOHARI] ([@github-ashahru04](https://github.com/ashahru04))
- **Responsibilities:** Builds the chatbot interface (HTML/CSS, JavaScript, Gradio, Streamlit, or Flask) and connects the backend endpoint or local inference script.
- **GitHub Deliverables:** Commits to `/app` or `/ui`.

---

### 3. Backend Developer / Model Integrator
- **Member:** [AFIQ MUHAIMIN BIN NASMI ZARUDIN] ([@github-ZeyusPkiToncit](https://github.com/ZeyusPkiToncit))
- **Responsibilities:** Loads the model (Hugging Face Transformers or API), integrates the custom dataset, writes prompt templates, and handles optional fine-tuning.
- **GitHub Deliverables:** Commits to `/src`.

---

### 4. Domain Specialist
- **Member:** [SYAHIRUL HAKIM BIN KAMARUZAMAN] ([@github-syahirulhakim01-design](https://github.com/syahirulhakim01-design))
- **Responsibilities:** Creates or collects the custom dataset, designs domain-specific prompts, writes example user questions and expected answers, and validates chatbot accuracy.
- **GitHub Deliverables:** Commits to `/data`, prompts, and test cases.

---

## Frontend Overview (`app/`)

The frontend web interface in `app/` enables users to ask natural-language questions about the restaurant menu (such as budget limits, spicy/non-spicy preferences, vegetarian options, local Malaysian dishes, light meals, drinks, and desserts) or click one-click sample prompt chips.

### Frontend Files
- `app/index.html` — Main semantic chat layout, dataset-aligned quick-prompt chips, and accessible message input form.
- `app/style.css` — Responsive styling, message bubble alignment, gradient backdrop, and mobile layout rules (`@media (max-width: 600px)`).
- `app/script.js` — Client-side query normalization, prompt chip handlers, chat history rendering, and backend API request/error handling.

## Running the Frontend Locally

1. Ensure the backend API server is running on `http://127.0.0.1:8000` (configured via backend `.env`, keeping API keys strictly on the server side).
2. Start a local static HTTP server for the `app/` folder:
   ```bash
   python -m http.server 5500 --directory app