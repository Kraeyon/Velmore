# 🚨 FIRST TIME SETUP - READ THIS!

## If you just cloned this repository or pulled new code...

### You might see this error:
```
python : The term 'python' is not recognized...
```
or
```
No Python at "C:\Program Files\Python312\python.exe"
```

## ✅ SOLUTION: Run the setup script!

The `venv` folder (virtual environment) is **NOT included** in the repository. This is normal and correct!

Every person who clones the repository needs to create their own virtual environment.

---

## 🎯 Quick Fix (Windows)

Just run this one command:

```bash
setup.bat
```

That's it! This will:
- ✅ Create the `venv` folder with Python
- ✅ Install all required packages
- ✅ Set up the database

Then you can use all the other scripts:
- `start_server.bat` - Start the development server
- `setup_test_accounts.bat` - Create test users
- etc.

---

## 📝 Why does this happen?

1. **You commit and push your code** → The `venv` folder is ignored (by `.gitignore`)
2. **Someone clones the repository** → They don't get the `venv` folder
3. **They try to run scripts** → Error! No Python found in `venv\Scripts\`

**This is CORRECT behavior!** Virtual environments should never be committed to Git.

---

## 🔄 For Team Members

When you:
- Clone the repository for the first time
- Pull major updates
- Switch computers
- Delete your `venv` folder by accident

**Always run:** `setup.bat`

---

## 🐧 Mac/Linux Users

If you're on Mac or Linux, use these commands instead:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
```

---

## ✅ How to know if you're set up correctly

After running `setup.bat`, you should see:
- A `venv` folder in your project directory
- Scripts work without errors:
  - `start_server.bat` starts the server
  - No "python not found" errors

---

## 🆘 Still having issues?

1. **Make sure Python is installed** on your computer
   - Download from: https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"

2. **Delete the `venv` folder** (if it exists) and run `setup.bat` again

3. **Check that you're in the project directory**:
   ```bash
   cd "C:\Users\Kristofer Gerard\Desktop\School\appdev"
   ```

4. **Ask for help** with the specific error message you're seeing

---

## 📚 More Information

- See [README.md](README.md) for full documentation
- See [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) for detailed setup guide
- See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment instructions

---

**Remember: Always run `setup.bat` first when setting up on a new computer! 🚀**
