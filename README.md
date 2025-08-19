# Loaded.gg Asset Optimization

## How to Set up:
1. Create virtual environment
   ```bash
   python -m venv venv
   ```
2. Activate virtual environment
   ```bash
   source venv/bin/activate
   ```
3. Run sql script
   ```bash
   psql -U user -d database -f initiate.sql
   ```
5. Start query 
   ```bash
   python discord_role_server.py -port -host -database -user -password
   ```
   
