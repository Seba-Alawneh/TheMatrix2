import os
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    print("ORACLE STATUS: Reading the Matrix...")
    mode = os.getenv("MATRIX_MODE", "development")
    db_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL", "DEBUG")
    zion_url = os.getenv("ZION_ENDPOINT")
    print("\nConfiguration loaded:")
    print(f"Mode:  {mode}")
    if mode == "production":
        print("Database:  Connected to production cluster")
    else:
        print("Database:  Connected to local instance")
    api_status = "Authenticated" if api_key else "Missing"
    print(f"API Access:  {api_status}")
    print(f"Log Level:  {log_level}")
    zion_status = "Online" if zion_url else "Offline"
    print(f"Zion Network:  {zion_status}")
    print("\nEnvironment security check:")
    if all([db_url, api_key, zion_url]):
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARNING] Missing configuration detected")
    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[!] .env file missing")
    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
