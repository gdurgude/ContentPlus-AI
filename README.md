## 🔌 API Endpoints

### Generate Content Ideas
**POST** `/api/generate-ideas`

Request:
```json
{
  "niche": "tech comedy",
  "past_posts": ["Funny post 1", "Funny post 2"],
  "platforms": ["youtube", "tiktok", "instagram"]
}
```

Response:
```json
{
  "status": "success",
  "ideas": [
    {
      "title": "Bug vs Feature",
      "hook": "When your code does something unexpected",
      "script": "Show code doing something weird...",
      "hashtags": ["#coding", "#devhumor", ...],
      "best_platform": "tiktok",
      "posting_time": "Tuesday 3pm",
      "why_it_works": "Developers relate to bugs..."
    }
  ]
}
```

### Health Check
**GET** `/health`

Response:
```json
{
  "status": "healthy"
}
```

## 🔑 Getting an API Key

### Option 1: Anthropic Claude (Recommended)
1. Go to https://console.anthropic.com
2. Sign up or log in
3. Add payment method
4. Go to API Keys section
5. Create new key
6. Copy and paste into `.env`

### Option 2: Groq (Free)
1. Go to https://console.groq.com
2. Sign up
3. Get API key instantly
4. Add to `.env`: `GROQ_API_KEY=your-key`

### Option 3: OpenRouter (Free tier available)
1. Go to https://openrouter.ai
2. Sign up
3. Get API key
4. Add to `.env`: `OPENROUTER_API_KEY=your-key`

## 🎨 Customization

### Change AI Model
Edit `backend/main.py` line with `model=`:
```python
model="claude-opus-4-1",  # Change this
```

### Modify Frontend Colors
Edit `frontend/src/App.css`:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Add More Niches
Add to `NICHE_IDEAS` dictionary in `backend/main.py`

## 📊 Current Status

- ✅ Full-stack architecture complete
- ✅ Frontend UI/UX polished
- ✅ Backend API working
- ✅ Local deployment functional
- 🔄 AI integration (Claude/Groq/OpenRouter ready)
- 📋 Hardcoded ideas for testing

## 🚀 Future Enhancements

- [ ] User authentication & profiles
- [ ] Save/favorite ideas
- [ ] Export to PDF/CSV
- [ ] Analytics dashboard
- [ ] Multi-user collaboration
- [ ] Cloud deployment (Vercel/Railway)
- [ ] Mobile app (React Native)
- [ ] Content calendar integration
- [ ] Social media auto-posting
- [ ] Advanced filtering & sorting

## 🐛 Troubleshooting

**Backend won't start?**
- Make sure `venv` is activated
- Check Python version: `python --version`
- Install missing packages: `pip install -r requirements.txt`

**Frontend won't connect to backend?**
- Ensure backend is running on `http://127.0.0.1:8001`
- Check CORS settings in `backend/main.py`
- Clear browser cache and refresh

**API key not working?**
- Verify API key is correct in `.env`
- Check you have credits/balance with provider
- Try different API provider (Groq, OpenRouter)

## 📝 License

MIT License - feel free to use for personal or commercial projects

## 👨‍💻 Author

**Aditya Sudesh Khavanekar**
- GitHub: [@gdurgude](https://github.com/gdurgude)
- Email: Contact via GitHub

## 🤝 Contributing

Have ideas? Found a bug? Want to improve ContentPlus?

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## ⭐ Support

If you find ContentPlus useful, please:
- ⭐ Star this repository
- 🐛 Report bugs
- 💡 Suggest features
- 📢 Share with others

---

**Made with ❤️ for content creators**