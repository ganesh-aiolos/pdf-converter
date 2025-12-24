# PDF to DOCX Converter - Vercel Deployment

A modern, serverless PDF to DOCX converter deployed on Vercel.

![Screenshot](https://via.placeholder.com/800x400/0a0a0f/6366f1?text=PDF+to+DOCX+Converter)

## ✨ Features

- 🎨 **Beautiful UI** - Modern dark theme with smooth animations
- 📤 **Drag & Drop** - Simply drag your PDF onto the page
- ⚡ **Fast Conversion** - Serverless processing with pdf2docx
- 🔒 **Secure** - Files processed in memory, never stored
- 📱 **Responsive** - Works on desktop and mobile

## 🚀 Deploy to Vercel

### Option 1: One-Click Deploy

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/YOUR_USERNAME/pdf-converter-vercel)

### Option 2: Manual Deployment

#### Prerequisites
- [Node.js](https://nodejs.org/) installed
- [Vercel CLI](https://vercel.com/cli) installed
- A [Vercel account](https://vercel.com/signup)

#### Steps

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy the project**
   ```bash
   cd pdf-converter-vercel
   vercel
   ```

4. **Follow the prompts**
   - Set up and deploy: `Y`
   - Which scope: Select your account
   - Link to existing project: `N`
   - Project name: `pdf-converter` (or your choice)
   - Directory: `./`
   - Override settings: `N`

5. **Deploy to production**
   ```bash
   vercel --prod
   ```

Your app will be live at `https://your-project.vercel.app`

### Option 3: GitHub Integration

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/pdf-converter-vercel.git
   git push -u origin main
   ```

2. **Import in Vercel**
   - Go to [vercel.com/new](https://vercel.com/new)
   - Click "Import Git Repository"
   - Select your repository
   - Click "Deploy"

## 📁 Project Structure

```
pdf-converter-vercel/
├── api/
│   └── convert.py      # Serverless API function
├── public/
│   └── index.html      # Frontend application
├── requirements.txt    # Python dependencies
├── vercel.json         # Vercel configuration
└── README.md
```

## ⚙️ Configuration

### Vercel Settings

The `vercel.json` file configures:

| Setting | Value | Description |
|---------|-------|-------------|
| `memory` | 1024 MB | Function memory allocation |
| `maxDuration` | 60s | Maximum execution time |

### Limits

| Limit | Value | Reason |
|-------|-------|--------|
| File Size | 10 MB | Serverless function payload limit |
| Pages | 50 | Prevent timeout on large documents |
| Timeout | 60s | Vercel Pro function limit |

> **Note**: For larger files, consider the self-hosted version with FastAPI.

## 🔧 Local Development

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run locally**
   ```bash
   cd api
   python convert.py
   ```

3. **Open browser**
   Navigate to `http://localhost:8000`

Or use Vercel CLI for local development:
```bash
vercel dev
```

## 🔒 Security

- ✅ Files are processed in memory only
- ✅ No file storage on disk
- ✅ Temporary files immediately deleted
- ✅ HTTPS enforced by Vercel
- ✅ No logging of file contents

## 📊 API Reference

### POST `/api/convert`

Convert a PDF file to DOCX.

**Request:**
```bash
curl -X POST https://your-app.vercel.app/api/convert \
  -F "file=@document.pdf"
```

**Response:**
- Success: DOCX file download
- Error: JSON with error details

**Headers:**
| Header | Description |
|--------|-------------|
| `X-Pages-Converted` | Number of pages converted |
| `Content-Disposition` | Filename for download |

### GET `/api/health`

Health check endpoint.

**Response:**
```json
{
  "status": "ok",
  "service": "PDF to DOCX Converter"
}
```

## 🎨 Customization

### Changing Colors

Edit the CSS variables in `public/index.html`:

```css
:root {
    --bg-dark: #0a0a0f;
    --accent: #6366f1;
    --success: #10b981;
    /* ... */
}
```

### Changing Limits

Edit `api/convert.py`:

```python
# Max file size (bytes)
if len(content) > 10 * 1024 * 1024:  # 10MB

# Max pages
if page_count > 50:
```

And update `vercel.json` for memory/timeout:

```json
{
  "functions": {
    "api/convert.py": {
      "memory": 1024,
      "maxDuration": 60
    }
  }
}
```

## 🐛 Troubleshooting

### "Function timed out"

- Reduce the file size or number of pages
- Upgrade to Vercel Pro for longer timeouts

### "File too large"

- Vercel has a 4.5MB request body limit on free tier
- Compress the PDF before uploading
- Use the self-hosted version for larger files

### "Conversion failed"

- Ensure the PDF is not password-protected
- Check if the PDF contains selectable text (not scanned images)
- Try opening and re-saving the PDF with a different tool

## 📝 License

MIT License - Feel free to use in your projects!

## 🙏 Credits

- [pdf2docx](https://github.com/ArtifexSoftware/pdf2docx) - Conversion engine
- [FastAPI](https://fastapi.tiangolo.com/) - Python web framework
- [Vercel](https://vercel.com/) - Serverless platform

---

Made with ❤️ for document conversion
