# Render Deployment

## 1. Push Project To GitHub
Render deploys from a Git repository.

If this folder has no git history, run:

```powershell
git init
git add .
git commit -m "Prepare Render deployment"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## 2. Create Web Service On Render
1. Open Render dashboard.
2. Choose New +, then Web Service.
3. Connect your GitHub repo.
4. Render detects the configuration in render.yaml automatically.

## 3. Required Environment Variable
Set OPENAI_API_KEY in Render dashboard for the service.

## 4. Deploy And Verify
After deploy, test:
- /api/health
- /login
- login -> /dashboard
- /categories and /impact (authenticated)

## Notes
- The app currently uses SQLite via DATABASE_URL.
- On free instances, local disk is ephemeral, so data may reset on restart.
- For persistent production data, migrate to a managed database (for example PostgreSQL).
