# csc649-group-2-menu-recommendations

A menu recommendations chatbot for CSC649 group project.

## Frontend Overview (`app/`)

The frontend web interface in `app/` enables users to ask natural-language questions about the restaurant menu (such as budget limits, spicy/non-spicy preferences, vegetarian options, local Malaysian dishes, light meals, drinks, and desserts) or click one-click sample prompt chips.

### Frontend Files
- `app/index.html` — Main semantic chat layout, dataset-aligned quick-prompt chips, and accessible message input form.
- `app/styles.css` — Responsive styling, message bubble alignment, gradient backdrop, and mobile layout rules (`@media (max-width: 600px)`).
- `app/script.js` — Client-side query normalization, prompt chip handlers, chat history rendering, and backend API request/error handling.

## Running the Frontend Locally

1. Ensure the backend API server is running on `http://127.0.0.1:8000` (configured via backend `.env`, keeping API keys strictly on the server side).
2. Start a local static HTTP server for the `app/` folder:
   ```bash
   python -m http.server 5500 --directory app
