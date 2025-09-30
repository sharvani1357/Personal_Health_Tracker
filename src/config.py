from supabase import create_client, Client

# Replace with your actual Supabase project URL and API key
SUPABASE_URL="https://pikqbwtaiieelreiybtu.supabase.co"
SUPABASE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBpa3Fid3RhaWllZWxyZWl5YnR1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTgxNzA2NTYsImV4cCI6MjA3Mzc0NjY1Nn0.b53N2AnbVpkK0oo6_phkBn_d2usHLfanieheRcLujQ4"

# Safety check to make sure credentials are provided
if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase URL and Key must be provided in config.py!")

# Create Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
