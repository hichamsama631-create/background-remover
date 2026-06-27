# AI Free Hub - Background Remover

A professional, open-source AI-powered background removal website.

## Features
- **Open Source AI** - Uses [rembg](https://github.com/danielgatis/rembg) (ONNX Runtime) — completely free, no paid API
- **Drag & Drop Upload** - Easy drag-and-drop or click-to-upload interface
- **Automatic Background Removal** - AI processes images instantly
- **Side-by-Side Comparison** - Original and result displayed side-by-side
- **High Quality PNG Download** - No watermark, no quality loss
- **Progress Bar** - Visual feedback during processing
- **Bilingual** - Arabic (العربية) and English support
- **SEO Optimized** - Meta tags, robots.txt, structured data
- **AdSense Ready** - Ad placement slots ready for Google AdSense
- **Privacy First** - Images are processed in memory and never stored
- **Responsive** - Works on mobile, tablet, and desktop

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **rembg** - Open-source background removal library (ONNX Runtime)
- **Pillow** - Image processing
- **Uvicorn** - ASGI server

### Frontend
- **React + TypeScript** - Modern UI framework
- **Vite** - Fast build tool
- **Tailwind CSS** - Utility-first CSS
- **React Router** - Client-side routing
- **Lucide React** - Icons

## Project Structure

```
.
├── backend/
│   ├── main.py              # FastAPI application
│   └── requirements.txt     # Python dependencies
├── src/
│   ├── contexts/
│   │   └── LanguageContext.tsx  # Bilingual support
│   ├── hooks/
│   │   └── useLanguage.ts      # Language hook
│   ├── components/
│   │   ├── Navbar.tsx          # Navigation
│   │   ├── Layout.tsx          # Page layout
│   │   ├── Footer.tsx          # Footer
│   │   ├── AdBanner.tsx        # Ad placement (top)
│   │   └── AdSidebar.tsx       # Ad placement (sidebar)
│   └── pages/
│       ├── HomePage.tsx        # Homepage
│       ├── RemoveBgPage.tsx    # Background removal tool
│       ├── PrivacyPage.tsx     # Privacy Policy
│       ├── TermsPage.tsx       # Terms of Use
│       └── ContactPage.tsx     # Contact Us
├── dist/                      # Production build (frontend)
├── index.html                 # Entry point
├── package.json               # Node dependencies
├── tailwind.config.js         # Tailwind configuration
├── vite.config.ts             # Vite configuration
└── README.md                  # This file
```

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+

### 1. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

Or on systems with externally managed Python:
```bash
pip3 install --break-system-packages -r requirements.txt
```

### 2. Install Frontend Dependencies

```bash
cd ..
npm install
```

### 3. Build Frontend

```bash
npm run build
```

### 4. Start Backend

```bash
cd backend
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000
```

The backend will serve the frontend from the `dist/` folder.

### 5. Access the Application

- **Website**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Health Check**: http://localhost:8000/health

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/stats` | GET | Processing statistics |
| `/remove-bg` | POST | Upload image, get PNG with background removed |
| `/api/docs` | GET | Swagger UI documentation |

## How It Works

1. User uploads an image via the frontend
2. Frontend sends the image to `POST /remove-bg` on the backend
3. Backend runs the rembg model (ONNX Runtime) to remove the background
4. Backend returns the processed PNG image
5. User downloads the result

The AI model (`u2net.onnx`) is downloaded automatically on first run (~176MB).

## AdSense Setup

To add Google AdSense:

1. Add your AdSense verification code in `index.html`:
```html
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXX"
     crossorigin="anonymous"></script>
```

2. Replace `<AdBanner />` and `<AdSidebar />` components with actual AdSense code:
```html
<ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-XXXX" data-ad-slot="XXXX" data-ad-format="auto"></ins>
<script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
```

## SEO Optimization

- Meta tags for title, description, and keywords
- Open Graph tags for social sharing
- robots.txt for search engine crawling
- Semantic HTML structure
- Semantic URLs (`/remove-bg`, `/privacy`, `/terms`, `/contact`)
- Language switching (hreflang attributes)

## Deployment Options

### Free Hosting Options

#### Option 1: Render (Free Tier)
1. Create a GitHub repo and push the code
2. Go to [render.com](https://render.com) and sign up
3. Click "New Web Service" and connect your GitHub repo
4. Set:
   - Build Command: `pip install -r backend/requirements.txt && npm install && npm run build`
   - Start Command: `cd backend && python3 -m uvicorn main:app --host 0.0.0.0 --port 8000`
5. Deploy

#### Option 2: Railway (Free Tier)
1. Create a GitHub repo
2. Go to [railway.app](https://railway.app) and sign up
3. Deploy from GitHub
4. Set environment variables if needed

#### Option 3: PythonAnywhere (Free Tier)
1. Sign up at [pythonanywhere.com](https://pythonanywhere.com)
2. Upload your backend files
3. Set up a WSGI app pointing to `main:app`
4. Upload the frontend `dist` folder to the static files section

#### Option 4: Self-Hosted (VPS)
- Use a VPS from [Hetzner](https://hetzner.com), [DigitalOcean](https://digitalocean.com), or [Vultr](https://vultr.com)
- Install Python, Node.js, and nginx
- Run the backend with systemd
- Use nginx as reverse proxy

## License

MIT - Free for personal and commercial use.

## Credits

- Background removal: [rembg](https://github.com/danielgatis/rembg) by Daniel Gatis
- UI: React, Tailwind CSS, Lucide Icons
- AI Model: U²-Net (U-Square-Net) by Xu et al.
