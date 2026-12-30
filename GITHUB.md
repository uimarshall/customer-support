Here’s the process from the beginning, using SSH. Your current repository, `uimarshall/customer-support`, already exists, so you don’t need to create it again.

### 1. Create a repository on GitHub

For a **new** project:

1. Sign in to GitHub and select **+ → New repository**.
2. Enter a repository name and choose public or private.
3. If you already have local project files, leave **Add a README**, `.gitignore`, and license unchecked.
4. Select **Create repository**.

### 2. Open your project folder

```bash
cd /home/uimarshall/code/customer-support-agent
```

### 3. Initialize Git

For a new local project that isn’t already a Git repository:

```bash
git init -b main
```

**Skip this for your current project:** it is already initialized.

### 4. Check SSH authentication

Since you already set up SSH, run:

```bash
ssh -T git@github.com
```

A successful message confirms authentication and says GitHub does not provide shell access. That is expected.

### 5. Connect the repository to GitHub

For a new local repository with **no** `origin` remote:

```bash
git remote add origin git@github.com:uimarshall/customer-support.git
```

Your current project already has an `origin` remote, so use this instead to switch it to SSH:

```bash
git remote set-url origin git@github.com:uimarshall/customer-support.git
```

Verify the URL:

```bash
git remote -v
```

### 6. Stage and commit your files

```bash
git status
git add .
git diff --cached
git commit -m "Initial commit"
```

Before committing, check that the staged changes contain no passwords, tokens, or other secrets. If there is nothing new to commit, skip the commit command.

### 7. Push to GitHub

```bash
git push -u origin main
```

Then refresh the repository page on GitHub to see your files.

### 8. Push future changes

```bash
git status
git add .
git diff --cached
git commit -m "Describe your changes"
git push
```
