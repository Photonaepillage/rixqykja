# rixqykja

## Prerequisites

Before setting up the project, ensure the following tools are installed on your system:

- [Git](https://git-scm.com/downloads) (v2.30+)
- [Node.js](https://nodejs.org/) (v18+ recommended) and npm (v9+)
- A code editor such as [VS Code](https://code.visualstudio.com/)

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Photonaepillage/rixqykja.git
cd rixqykja
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Configuration

Copy the example environment file and update it with your settings:

```bash
cp .env.example .env
```

Open `.env` and configure the required variables:

| Variable   | Description              | Default         |
| ---------- | ------------------------ | --------------- |
| `PORT`     | Port the server runs on  | `3000`          |
| `NODE_ENV` | Environment mode         | `development`   |
| `API_KEY`  | API key for external services | *(required)* |

### 4. Run the Project

Start the development server:

```bash
npm run dev
```

The application will be available at `http://localhost:3000`.

### 5. Run Tests

```bash
npm test
```

## Project Structure

```
rixqykja/
├── README.md
├── package.json
├── .env.example
├── src/            # Application source code
│   └── index.js
└── tests/          # Test files
```

## Troubleshooting

- **`npm install` fails:** Make sure you are using Node.js v18 or later. Run `node -v` to check your version.
- **Port already in use:** Change the `PORT` value in your `.env` file to an available port.
- **Missing API key:** Ensure you have set `API_KEY` in your `.env` file before starting the server.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "Add my feature"`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request