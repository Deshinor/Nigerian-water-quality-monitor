# 🚀 Detailed Setup Instructions

This guide provides step-by-step instructions for setting up the EcoStream NSDWQ Water Quality Intelligence System.

## 📋 Prerequisites

### System Requirements
- **Operating System**: Windows 10+, macOS 10.14+, or Linux
- **Python**: Version 3.8 or higher
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: 500MB free space

### Check Python Installation
```bash
python --version
# or
python3 --version
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/)

## 🔧 Installation Methods

### Method 1: Quick Setup (Recommended)

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ecostream-nsdwq.git
cd ecostream-nsdwq
```

2. **Run the setup script**

**Windows:**
```bash
setup.bat
```

**macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

The script will:
- Create a virtual environment
- Install all dependencies
- Download sample data
- Launch the application

### Method 2: Manual Setup

#### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/ecostream-nsdwq.git
cd ecostream-nsdwq
```

#### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

#### Step 3: Upgrade pip
```bash
python -m pip install --upgrade pip
```

#### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 5: Verify Installation
```bash
python -c "import streamlit; import pandas; import sklearn; print('✅ All packages installed successfully!')"
```

#### Step 6: Run the Application
```bash
streamlit run analyzer_reimagined.py
```

The dashboard will open in your browser at `http://localhost:8501`

## 🐳 Docker Setup (Alternative)

If you prefer using Docker:

1. **Build the image**
```bash
docker build -t ecostream-nsdwq .
```

2. **Run the container**
```bash
docker run -p 8501:8501 ecostream-nsdwq
```

3. **Access the app**
Open `http://localhost:8501` in your browser

## 📊 Preparing Your Data

### Required CSV Format

Create a CSV file with the following structure:

```csv
Date,pH,Iron,Lead,Turbidity,DO,E_coli,Nitrate,Location,State
2024-01-01,7.2,0.15,0.005,2.3,8.5,0,25,Lagos,Lagos
2024-01-02,7.5,0.28,0.008,3.1,7.8,1,30,Ibadan,Oyo
```

### Column Requirements

**Mandatory:**
- `Date`: Format as YYYY-MM-DD or DD/MM/YYYY
- At least ONE water quality parameter

**Optional (but recommended):**
- `Location`: City/Town name
- `State`: Nigerian state name

### Parameter Names (Use These Exact Names)

- `pH` - Acidity/Alkalinity
- `DO` - Dissolved Oxygen (mg/L)
- `Iron` - Iron content (mg/L)
- `Lead` - Lead content (mg/L)
- `Turbidity` - Turbidity (NTU)
- `E_coli` - E. coli count (CFU/100mL)
- `Nitrate` - Nitrate content (mg/L)
- `TDS` - Total Dissolved Solids (mg/L)
- `Conductivity` - Electrical conductivity (μS/cm)

### Excel Format

If using Excel (.xlsx), save your data in the **first sheet** with the same column structure.

## 🛠️ Troubleshooting

### Issue 1: Python Not Found
```
'python' is not recognized as an internal or external command
```

**Solution:**
- Reinstall Python and check "Add Python to PATH" during installation
- Use `python3` instead of `python` on macOS/Linux

### Issue 2: pip Install Fails
```
ERROR: Could not find a version that satisfies the requirement...
```

**Solution:**
```bash
python -m pip install --upgrade pip
pip install --upgrade setuptools wheel
pip install -r requirements.txt
```

### Issue 3: Streamlit Won't Start
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**
- Ensure virtual environment is activated (you should see `(venv)`)
- Reinstall dependencies: `pip install -r requirements.txt`

### Issue 4: Port Already in Use
```
OSError: [Errno 48] Address already in use
```

**Solution:**
```bash
streamlit run analyzer_reimagined.py --server.port 8502
```

### Issue 5: Data Upload Fails
```
Error: Cannot parse uploaded file
```

**Solution:**
- Check file format (CSV or Excel only)
- Verify column names match expected format
- Ensure no special characters in column names
- Check for empty rows at the top of your file

## 🔄 Updating the Application

### Get Latest Version
```bash
cd ecostream-nsdwq
git pull origin main
pip install -r requirements.txt --upgrade
```

## 🌐 Deployment

### Deploy to Streamlit Cloud (Free)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select your repository
6. Set main file path: `analyzer_reimagined.py`
7. Click "Deploy"

Your app will be live at: `https://yourusername-ecostream-nsdwq.streamlit.app`

### Deploy to Heroku

1. Create `Procfile`:
```
web: streamlit run analyzer_reimagined.py --server.port=$PORT --server.address=0.0.0.0
```

2. Deploy:
```bash
heroku create your-app-name
git push heroku main
heroku open
```

## 📱 Mobile Access

The dashboard is mobile-responsive. Access from any device using:
- **Local Network**: `http://YOUR_IP:8501`
- **Deployed**: Your Streamlit Cloud URL

## 💾 Backup and Data Management

### Backup Your Data
```bash
# Windows
xcopy data\*.csv backup\ /Y

# macOS/Linux
cp data/*.csv backup/
```

### Database Integration (Advanced)

To connect to a database instead of CSV:

```python
# Add to analyzer_reimagined.py
import sqlalchemy

def load_data_from_db():
    engine = sqlalchemy.create_engine('postgresql://user:pass@host/db')
    df = pd.read_sql('SELECT * FROM water_quality', engine)
    return df
```

## 🔐 Security Best Practices

1. **Don't commit sensitive data**
   - Add actual data files to `.gitignore`
   - Use sample data in repository

2. **Use environment variables for credentials**
   ```bash
   # .env file
   DB_PASSWORD=your_password
   API_KEY=your_api_key
   ```

3. **Keep dependencies updated**
   ```bash
   pip list --outdated
   pip install --upgrade package_name
   ```

## 📞 Getting Help

If you encounter issues:

1. **Check the documentation**: Read README.md and this SETUP.md
2. **Search existing issues**: [GitHub Issues](https://github.com/yourusername/ecostream-nsdwq/issues)
3. **Ask for help**: Create a new issue with:
   - Python version
   - Operating system
   - Error message (full traceback)
   - Steps to reproduce

## ✅ Next Steps

After successful setup:

1. ✅ Upload your water quality data
2. ✅ Explore the Historical Analysis tab
3. ✅ Check NSDWQ Compliance status
4. ✅ Generate 30-day predictions
5. ✅ Identify geographic hotspots
6. ✅ Export reports for stakeholders

---

**Need more help?** Email: support@ecostream-nsdwq.com