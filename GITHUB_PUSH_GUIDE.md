═══════════════════════════════════════════════════════════════════════════════
  PUSHING TO GITHUB - STEP-BY-STEP GUIDE
═══════════════════════════════════════════════════════════════════════════════

Your local git repository has been created and is ready to push to GitHub!

Here's exactly what you need to do:

═══════════════════════════════════════════════════════════════════════════════
STEP 1: CREATE THE REPOSITORY ON GITHUB
═══════════════════════════════════════════════════════════════════════════════

1. Go to https://github.com/new
2. Fill in the form:
   Repository name: markdown-frontmatter-processor
   Description: Python utility to add YAML frontmatter to markdown files
   Public/Private: Public (as requested)
   
3. DO NOT initialize with README, .gitignore, or license (we already have these)
4. Click "Create repository"

You'll be taken to a page showing commands. We'll use the instructions below instead.

═══════════════════════════════════════════════════════════════════════════════
STEP 2: FIND YOUR LOCAL REPOSITORY
═══════════════════════════════════════════════════════════════════════════════

The repository has been created at:
/home/claude/markdown-frontmatter-processor/

But you'll need to work with it on YOUR local Windows machine.

Copy the entire folder to your computer:
- From: /home/claude/markdown-frontmatter-processor/
- To: C:\Users\YourUsername\markdown-frontmatter-processor\

(Or wherever you want to keep your projects)

═══════════════════════════════════════════════════════════════════════════════
STEP 3: OPEN COMMAND PROMPT AND NAVIGATE TO YOUR REPO
═══════════════════════════════════════════════════════════════════════════════

Windows Command Prompt:
```
cd C:\Users\YourUsername\markdown-frontmatter-processor
```

Or use PowerShell:
```
cd C:\Users\YourUsername\markdown-frontmatter-processor
```

═══════════════════════════════════════════════════════════════════════════════
STEP 4: CONFIGURE GIT (First time only)
═══════════════════════════════════════════════════════════════════════════════

Set your name and email globally (one time):

```
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Replace "Your Name" and "your.email@example.com" with your actual info.

═══════════════════════════════════════════════════════════════════════════════
STEP 5: ADD GITHUB AS REMOTE
═══════════════════════════════════════════════════════════════════════════════

Replace YOUR_USERNAME with your actual GitHub username:

```
git remote add origin https://github.com/YOUR_USERNAME/markdown-frontmatter-processor.git
```

Example:
```
git remote add origin https://github.com/john-smith/markdown-frontmatter-processor.git
```

═══════════════════════════════════════════════════════════════════════════════
STEP 6: PUSH TO GITHUB
═══════════════════════════════════════════════════════════════════════════════

Push your code to GitHub:

```
git branch -M main
git push -u origin main
```

When prompted for credentials:
- Username: your GitHub username
- Password: your GitHub personal access token (NOT your regular password)

═══════════════════════════════════════════════════════════════════════════════
GETTING A PERSONAL ACCESS TOKEN (If needed)
═══════════════════════════════════════════════════════════════════════════════

If GitHub asks for a "password" when pushing, you need a Personal Access Token:

1. Go to https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Add a note: "Git push from command line"
4. Select scopes: repo, write:packages, delete:packages
5. Click "Generate token"
6. Copy the token (it won't show again)

Use this token as your "password" when git asks.

═══════════════════════════════════════════════════════════════════════════════
ALTERNATIVE: USE SSH KEYS (More Secure)
═══════════════════════════════════════════════════════════════════════════════

If you prefer SSH (more secure, no passwords):

1. Generate SSH key:
   ```
   ssh-keygen -t ed25519 -C "your.email@example.com"
   ```
   (Press Enter for all prompts to use defaults)

2. Add to SSH agent:
   ```
   eval $(ssh-agent -s)
   ssh-add %USERPROFILE%\.ssh\id_ed25519
   ```

3. Get your public key:
   ```
   type %USERPROFILE%\.ssh\id_ed25519.pub
   ```
   (Copy the entire output)

4. Add to GitHub:
   - Go to https://github.com/settings/keys
   - Click "New SSH key"
   - Title: "Windows Machine"
   - Paste your public key
   - Click "Add SSH key"

5. Use SSH remote instead:
   ```
   git remote remove origin
   git remote add origin git@github.com:YOUR_USERNAME/markdown-frontmatter-processor.git
   git push -u origin main
   ```

═══════════════════════════════════════════════════════════════════════════════
VERIFY IT WORKED
═══════════════════════════════════════════════════════════════════════════════

After pushing, check:
1. Go to https://github.com/YOUR_USERNAME/markdown-frontmatter-processor
2. You should see:
   ✅ README.md displayed
   ✅ frontmatter_processor.py in the file list
   ✅ LICENSE file
   ✅ .gitignore file
   ✅ Commit message showing "Initial commit..."

═══════════════════════════════════════════════════════════════════════════════
FUTURE PUSHES (Much easier!)
═══════════════════════════════════════════════════════════════════════════════

After the first push, all future updates are simple:

```
git add .
git commit -m "Your commit message here"
git push
```

═══════════════════════════════════════════════════════════════════════════════
TROUBLESHOOTING
═══════════════════════════════════════════════════════════════════════════════

"fatal: not a git repository"
→ Make sure you're in the correct directory:
  cd C:\Users\YourUsername\markdown-frontmatter-processor

"error: remote origin already exists"
→ The remote is already configured. Just run:
  git push -u origin main

"fatal: 'origin' does not appear to be a 'git' repository"
→ You need to add the remote first (Step 5)

"Authentication failed"
→ Check your personal access token or SSH key
→ Username is correct (not email)

═══════════════════════════════════════════════════════════════════════════════

Ready to push? Follow steps 1-6 above and you're done! 🚀

Questions? Check the GitHub docs: https://docs.github.com/en/get-started
